"""Categories and relationships between people from an Astro-Databank export (public people only, already loaded).

Run:  python scripts/load_adb_extra.py data/raw/adb/unz/adb_export_261214_0930.xml
"""
import os
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_all import person_ids  # noqa: E402
from load_rest import send  # noqa: E402


def main():
    by_key, _ = person_ids()
    names, cats, rels = {}, {}, {}
    for _, e in ET.iterparse(sys.argv[1]):
        if e.tag != "adb_entry":
            continue
        pid = by_key.get("adb:" + e.get("adb_id"))
        if pid is not None:
            for c in e.findall("research_data/categories/category"):
                cid = int(c.get("cat_id"))
                names[cid] = {"cat_id": cid, "label": c.text or ""}
                cats[(pid, cid)] = {"person_id": pid, "cat_id": cid, "notes": c.get("catnotes")}
            for r in e.findall("research_data/relationships/relationship"):
                other = r.get("rel_adb_id")
                rels[(r.get("rel_id"), pid)] = {
                    "rel_id": r.get("rel_id"), "person_id": pid, "other_adb_id": other,
                    "other_person_id": by_key.get("adb:" + other) if other else None,
                    "kind": r.get("relcat"), "description": r.text, "notes": r.get("relnotes")}
        e.clear()
    for table, rows, key in (("adb_category_names", names, "cat_id"), ("adb_person_categories", cats, "person_id,cat_id"),
                             ("adb_relationships", rels, "rel_id,person_id")):
        rows = list(rows.values())
        for i in range(0, len(rows), 5000):
            send(table, rows[i:i + 5000], key)
        print(table, len(rows), flush=True)


if __name__ == "__main__":
    main()
