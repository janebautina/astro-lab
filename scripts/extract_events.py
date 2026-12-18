"""Extraction of dated life events from Wikipedia texts with Claude.

Only the paragraphs of an article that contain a full date (day, month, year) are sent to the model.
Requests go as a batch (Message Batches API): half the price, results within a day.

Commands:
  python scripts/extract_events.py count  [N]   exact count of input tokens on N articles (free)
  python scripts/extract_events.py submit [N]   submit a batch: N trial articles, or all if N is not given
  python scripts/extract_events.py collect ID   wait for batch ID, save the events and compute the cost

Result: data/interim/extracted/<ID>.jsonl, one line per article.
Access: sign in with `ant auth login` or set the ANTHROPIC_API_KEY variable.
"""
import glob
import hashlib
import json
import os
import re
import sys
import time

import anthropic
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI_DIR = os.path.join(ROOT, "data/raw/wikipedia")
OUT_DIR = os.path.join(ROOT, "data/interim/extracted")
MODEL = "claude-opus-5-5"
PRICE_IN, PRICE_OUT = 4.00, 20.00  # $ per 1M tokens, price list as of 03.11.2026
BATCH_DISCOUNT = 0.5
MAX_TOKENS = 16000

MONTHS = (
    "janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre|"
    "january|february|march|april|may|june|july|august|september|october|november|december|"
    "januar|februar|märz|juni|juli|oktober|dezember|"
    "gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|dicembre|"
    "januari|februari|maart|mei|augustus|"
    "января|февраля|марта|апреля|мая|июня|июля|августа|сентября|октября|ноября|декабря|"
    "enero|febrero|abril|mayo|junio|julio|septiembre|octubre|noviembre|diciembre"
)
FULL_DATE = re.compile(
    rf"\b[0-3]?\d(?:er|\.|º)?\s+(?:de\s+)?(?:{MONTHS})\s+(?:de\s+)?(?:1[5-9]\d\d|20[0-2]\d)\b"
    rf"|\b(?:{MONTHS})\s+[0-3]?\d,\s+(?:1[5-9]\d\d|20[0-2]\d)\b", re.I)

SYSTEM = """You extract dated life events from a Wikipedia biography for a statistical study.

You receive the person's name and the paragraphs of their article (wiki markup, any language) that contain a full calendar date. Return every event that satisfies all of these:
- It happened to, or was done by, the person the article is about. Skip events of relatives, colleagues, institutions or countries unless the person took part (their own wedding, the birth or death of their own child, spouse or parent counts and is recorded as such).
- The text gives its date to the day. Do not guess or complete partial dates. Skip dates of publication, citation or page access.
- Skip the person's own birth.
- The date must be the date of the person's own event. Do not use the date of an outside event (a law, a declaration of war, an election held without them) as the date of something the person did "at that time".
- Skip dates given only as a limit ("by 14 March", "before", "until at least"). The end date of an explicit term of office or sentence is fine.

For each event give: the date as YYYY-MM-DD in the calendar the text uses; the kind; a category; a description in English of one to three sentences covering what happened, the circumstances the text gives (who, where, why) and the consequence for the person if the text states one, without adding anything the text does not say; and a short verbatim quote from the text (at most 15 words, original language) that contains the date, so a human can verify it. Set year_from_context to true when the quoted passage gives only the day and month and you took the year from nearby text, otherwise false.

Kinds: marriage, divorce, separation, child_birth, child_death, spouse_death, parent_death, appointment (took office, was hired, elected, promoted), dismissal (resigned, removed, retired, lost election), award, career_milestone (debut, premiere, publication, record, victory, founding), arrest, conviction, imprisonment, release, accident, injury, illness, attack (was assaulted, wounded, shot), military_event (enlisted, battle, captured), relocation (emigration, exile, move), financial (bankruptcy, big sale or purchase, inheritance), death, other.

Categories: career, love, children, money, misfortune, health, death, other.

You may receive articles about the same person in several languages. Report each event once, even if several articles mention it; when they disagree on a date, report the event once per distinct date and say so in the description. Take the quote from whichever article states the date most explicitly, copied exactly as written, including wiki markup.

If the text contains no qualifying event, return an empty list. Accuracy matters more than coverage: a wrong date or an event wrongly attributed to this person damages the study."""

KINDS = ["marriage", "divorce", "separation", "child_birth", "child_death", "spouse_death", "parent_death",
         "appointment", "dismissal", "award", "career_milestone", "arrest", "conviction", "imprisonment",
         "release", "accident", "injury", "illness", "attack", "military_event", "relocation", "financial",
         "death", "other"]
SCHEMA = {
    "type": "object",
    "properties": {"events": {"type": "array", "items": {
        "type": "object",
        "properties": {
            "date": {"type": "string"},
            "kind": {"type": "string", "enum": KINDS},
            "category": {"type": "string", "enum": ["career", "love", "children", "money", "misfortune",
                                                    "health", "death", "other"]},
            "description": {"type": "string"},
            "quote": {"type": "string"},
            "year_from_context": {"type": "boolean"},
        },
        "required": ["date", "kind", "category", "description", "quote", "year_from_context"],
        "additionalProperties": False,
    }}},
    "required": ["events"],
    "additionalProperties": False,
}


def dated_paragraphs(text):
    text = re.sub(r"(?s)<ref[^>]*?/>|<ref.*?</ref>", "", text)
    # service lines and bibliography: tables, templates, categories, source lists
    skip = ("|", "{{", "}}", "[[Cat", "[[Kat", "* {{", "*{{", "# {{")
    return [p for p in re.split(r"\n+", text) if FULL_DATE.search(p) and not p.lstrip().startswith(skip)]


def names():
    out = {}
    path = os.path.join(ROOT, "data/interim/persons.jsonl")
    for line in open(path, encoding="utf-8"):
        card = json.loads(line)
        labels = card.get("labels", {})
        out[card["qid"]] = labels.get("en") or next(iter(labels.values()), card["qid"])
    return out


def build(limit=None):
    """Requests per person: all articles of one person go in a single request.
    Trial: the first `limit` people by hash of the identifier."""
    name_of = names()
    by_person = {}
    for f in sorted(glob.glob(os.path.join(WIKI_DIR, "*.txt"))):
        qid, lang, _ = os.path.basename(f).split(".")
        paras = dated_paragraphs(open(f, encoding="utf-8").read())
        if paras:
            by_person.setdefault(qid, []).append(f"=== Article in language: {lang} ===\n\n" + "\n\n".join(paras))
    reqs = []
    for qid in sorted(by_person, key=lambda q: hashlib.sha256(q.encode()).hexdigest()):
        user = f"Person: {name_of.get(qid, qid)} (Wikidata {qid}).\n\n" + "\n\n".join(by_person[qid])
        reqs.append((qid, {
            "model": MODEL, "max_tokens": MAX_TOKENS,
            "system": [{"type": "text", "text": SYSTEM, "cache_control": {"type": "ephemeral"}}],
            "output_config": {"effort": "medium", "format": {"type": "json_schema", "schema": SCHEMA}},
            "messages": [{"role": "user", "content": user}],
        }))
        if limit and len(reqs) >= limit:
            break
    return reqs


def cost(tokens_in, tokens_out):
    return (tokens_in * PRICE_IN + tokens_out * PRICE_OUT) / 1e6 * BATCH_DISCOUNT


def cmd_count(client, limit):
    reqs = build(limit or 100)
    total = 0
    for _, p in reqs:
        total += client.messages.count_tokens(model=MODEL, system=p["system"], messages=p["messages"],
                                              output_config=p["output_config"]).input_tokens
    chars = sum(len(p["messages"][0]["content"]) for _, p in reqs)
    print(f"статей {len(reqs)}; входных токенов {total}; знаков текста {chars}; токенов на знак {total / chars:.3f}")


def cmd_submit(client, limit):
    reqs = build(limit)
    batch = client.messages.batches.create(requests=[
        Request(custom_id=cid, params=MessageCreateParamsNonStreaming(**p)) for cid, p in reqs])
    print(f"отправлено статей: {len(reqs)}; пакет: {batch.id}; состояние: {batch.processing_status}")


def cmd_collect(client, batch_id):
    while True:
        batch = client.messages.batches.retrieve(batch_id)
        if batch.processing_status == "ended":
            break
        print("в работе:", batch.request_counts.processing, flush=True)
        time.sleep(60)
    os.makedirs(OUT_DIR, exist_ok=True)
    t_in = t_out = events = 0
    problems = {}
    with open(os.path.join(OUT_DIR, batch_id + ".jsonl"), "w", encoding="utf-8") as out:
        for r in client.messages.batches.results(batch_id):
            if r.result.type != "succeeded":
                problems[r.result.type] = problems.get(r.result.type, 0) + 1
                continue
            msg = r.result.message
            u = msg.usage
            t_in += u.input_tokens + (u.cache_creation_input_tokens or 0) + (u.cache_read_input_tokens or 0)
            t_out += u.output_tokens
            if msg.stop_reason != "end_turn":  # refusal or cut off by length: the answer is incomplete, not used as data
                problems[msg.stop_reason] = problems.get(msg.stop_reason, 0) + 1
                continue
            text = next((b.text for b in msg.content if b.type == "text"), "")
            try:
                found = json.loads(text)["events"]
            except (ValueError, KeyError):
                problems["bad_json"] = problems.get("bad_json", 0) + 1
                continue
            events += len(found)
            out.write(json.dumps({"id": r.custom_id, "events": found}, ensure_ascii=False) + "\n")
    c = batch.request_counts
    print(f"успешно {c.succeeded}, ошибок {c.errored}, истекло {c.expired}, отменено {c.canceled}")
    print(f"событий {events}; входных токенов {t_in}; выходных токенов {t_out}")
    # Upper bound: cache reads are cheaper, here they are counted at the full input price.
    print(f"цена пакета не больше ${cost(t_in, t_out):.2f}")
    if problems:
        print("не вошли в результат:", problems)


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("count", "submit", "collect"):
        sys.exit(__doc__)
    client = anthropic.Anthropic()
    arg = sys.argv[2] if len(sys.argv) > 2 else None
    if sys.argv[1] == "count":
        cmd_count(client, int(arg) if arg else None)
    elif sys.argv[1] == "submit":
        cmd_submit(client, int(arg) if arg else None)
    else:
        cmd_collect(client, arg)


if __name__ == "__main__":
    main()
