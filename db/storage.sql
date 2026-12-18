-- Tables for full storage of the collected data in the database (17.12.2026).

-- The whole Gauquelin database, all columns of the source file ogdb-time.csv unchanged.
create table if not exists ogdb_raw (
  ogid text primary key, occu text, gqid text, muid text, fname text, gname text,
  date_local text, tzo text, date_ut text, place text, c1 text, c2 text, c3 text, cy text,
  lg text, lat text, geoid text,
  person_id bigint references persons(id) on delete set null,
  wikidata_qid text,               -- match found in Wikidata (if any)
  wikidata_candidates integer      -- how many candidates were found; only 1 is reliable
);

-- Computed charts: Swiss Ephemeris, Lahiri, true nodes.
-- Longitudes in the order: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu.
create table if not exists charts (
  person_id  bigint primary key references persons(id) on delete cascade,
  time_basis text not null,        -- 'ogdb-ut': time from the source; 'ogdb-restored': restored by us
  birth_ut   timestamp not null,
  jd_ut      double precision not null,
  lat        double precision not null,
  lon        double precision not null,
  ayanamsa   double precision,
  lagna_lon  double precision not null,
  graha_lon  double precision[] not null,
  graha_retrograde boolean[] not null
);

create table if not exists wikidata_cards (
  qid text primary key,
  person_id bigint references persons(id) on delete set null,
  card jsonb not null
);

-- Wikipedia article texts (wiki markup), licence CC BY-SA.
create table if not exists wikipedia_texts (
  qid  text not null,
  lang text not null,
  person_id bigint references persons(id) on delete set null,
  body text not null,
  primary key (qid, lang)
);

-- Experiment 5: all 792 checks on the training part.
create table if not exists pattern_scan_results (
  event text not null, feature text not null, people integer, events integer,
  observed double precision, expected double precision, z double precision,
  primary key (event, feature)
);

alter table ogdb_raw enable row level security;
alter table charts enable row level security;
alter table wikidata_cards enable row level security;
alter table wikipedia_texts enable row level security;
alter table pattern_scan_results enable row level security;
notify pgrst, 'reload schema';

-- Addition: everything that remained only in files.
-- The Wikidata search cache (wikidata_date_cache) was removed from the database on 18.12.2026 to save space; the file data/interim/wd_by_date.jsonl remains.
create table if not exists extraction_raw (        -- model responses from event extraction, all runs
  batch text not null, qid text not null, events jsonb not null, primary key (batch, qid)
);
create table if not exists adb_raw (               -- Astro-Databank sample records as in the source (XML)
  adb_id text primary key, person_id bigint references persons(id) on delete set null, entry_xml text not null
);
create table if not exists project_files (         -- experiment protocols and results, small service files
  path text primary key, body text not null
);
alter table extraction_raw enable row level security;
alter table adb_raw enable row level security;
alter table project_files enable row level security;
notify pgrst, 'reload schema';

-- Astro-Databank categories and relationships (assigned by the source editors; do not expose publicly).
create table if not exists adb_category_names (cat_id integer primary key, label text not null);
create table if not exists adb_person_categories (
  person_id bigint not null references persons(id) on delete cascade,
  cat_id integer not null, notes text, primary key (person_id, cat_id)
);
create table if not exists adb_relationships (
  rel_id text not null, person_id bigint not null references persons(id) on delete cascade,
  other_adb_id text, other_person_id bigint, kind text, description text, notes text,
  primary key (rel_id, person_id)
);
alter table adb_category_names enable row level security;
alter table adb_person_categories enable row level security;
alter table adb_relationships enable row level security;
notify pgrst, 'reload schema';
