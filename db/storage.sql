-- Таблицы для полного хранения собранных данных в базе (17.12.2026).

-- База Гоклена целиком, все столбцы исходного файла ogdb-time.csv без изменений.
create table if not exists ogdb_raw (
  ogid text primary key, occu text, gqid text, muid text, fname text, gname text,
  date_local text, tzo text, date_ut text, place text, c1 text, c2 text, c3 text, cy text,
  lg text, lat text, geoid text,
  person_id bigint references persons(id) on delete set null,
  wikidata_qid text,               -- найденное соответствие в Wikidata (если было)
  wikidata_candidates integer      -- сколько кандидатов нашлось; надёжно только 1
);

-- Рассчитанные карты: Swiss Ephemeris, Лахири, истинные узлы.
-- Долготы в порядке: Солнце, Луна, Марс, Меркурий, Юпитер, Венера, Сатурн, Раху, Кету.
create table if not exists charts (
  person_id  bigint primary key references persons(id) on delete cascade,
  time_basis text not null,        -- 'ogdb-ut': время из источника; 'ogdb-restored': восстановлено нами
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

-- Тексты статей Википедии (вики-разметка), лицензия CC BY-SA.
create table if not exists wikipedia_texts (
  qid  text not null,
  lang text not null,
  person_id bigint references persons(id) on delete set null,
  body text not null,
  primary key (qid, lang)
);

-- Опыт 5: все 792 проверки на обучающей части.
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

-- Дополнение: всё, что оставалось только в файлах.
-- Кэш поиска Wikidata (wikidata_date_cache) удалён из базы 18.12.2026 ради места; файл data/interim/wd_by_date.jsonl остался.
create table if not exists extraction_raw (        -- ответы модели при извлечении событий, все прогоны
  batch text not null, qid text not null, events jsonb not null, primary key (batch, qid)
);
create table if not exists adb_raw (               -- записи образца Astro-Databank как в источнике (XML)
  adb_id text primary key, person_id bigint references persons(id) on delete set null, entry_xml text not null
);
create table if not exists project_files (         -- протоколы и результаты опытов, мелкие служебные файлы
  path text primary key, body text not null
);
alter table extraction_raw enable row level security;
alter table adb_raw enable row level security;
alter table project_files enable row level security;
notify pgrst, 'reload schema';

-- Категории и связи Astro-Databank (присвоены редакторами источника; наружу не открывать).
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
