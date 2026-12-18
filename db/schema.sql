-- astro-lab: data bank (Supabase / Postgres).
-- Public people only. No personal data of the owner or of people around her may be stored here.

create table if not exists sources (
  id            text primary key,            -- 'wikidata', 'astro-databank', ...
  url           text not null,
  license       text,                        -- as stated by the source
  terms_read_on date,                        -- without this date nothing is loaded from the source
  notes         text
);

create table if not exists persons (
  id           bigint generated always as identity primary key,
  ext_key      text unique,                  -- record key in the first source: 'ogdb:<OGID>'
  wikidata_qid text unique,                  -- shared key for matching sources
  name         text not null,
  name_ru      text,
  sex          text,
  country      text,
  death_date   date,                         -- null = alive or unknown
  -- The sample part is assigned once on insertion and never changes afterwards:
  -- rules are selected on 'train' and tested on 'holdout'.
  split        text not null check (split in ('train', 'holdout')),
  created_at   timestamptz not null default now()
);

-- One person may have several versions of birth data from different sources.
create table if not exists births (
  id             bigint generated always as identity primary key,
  person_id      bigint not null references persons(id) on delete cascade,
  source_id      text not null references sources(id),
  source_ref     text,                       -- identifier or URL of the record in the source
  birth_date     date not null,
  birth_time     time,                       -- local time; null = unknown
  tz_offset_min  integer,                    -- offset from UTC in minutes at the moment of birth
  time_is_ut     boolean not null default false,  -- the time is already given in universal time
  coords_suspect boolean not null default false,  -- coordinates are suspect and need checking
  place_name     text,
  lat            double precision,
  lon            double precision,
  -- Reliability of the time on the Rodden scale: AA birth record, A from the person or family,
  -- B biography, C doubtful, DD conflicting data, X time unknown.
  rodden_rating  text check (rodden_rating in ('AA', 'A', 'B', 'C', 'DD', 'X')),
  time_origin    text,                       -- where the time comes from: 'birth certificate', 'from memory', ...
  is_rectified   boolean not null default false,  -- time rectified by an astrologer: not used in experiments
  unique (person_id, source_id)
);

create table if not exists events (
  id             bigint generated always as identity primary key,
  person_id      bigint not null references persons(id) on delete cascade,
  source_id      text not null references sources(id),
  source_ref     text,
  category       text not null check (category in
                   ('career', 'love', 'children', 'money', 'misfortune', 'health', 'death', 'other')),
  kind           text not null,              -- 'marriage', 'divorce', 'child_birth', 'position_start', 'award', ...
  event_date     date not null,
  date_precision text not null check (date_precision in ('day', 'month', 'year')),
  details        jsonb,
  unique (person_id, source_id, kind, event_date, source_ref)
);

create index if not exists events_person_idx on events (person_id);
create index if not exists events_kind_idx   on events (kind, date_precision);
create index if not exists births_rating_idx on births (rodden_rating) where not is_rectified;

-- People suitable for experiments with houses and periods: reliable time, not rectified.
drop view if exists persons_timed;
create view persons_timed as
select p.*, b.birth_date, b.birth_time, b.tz_offset_min, b.time_is_ut, b.lat, b.lon, b.coords_suspect,
       b.rodden_rating, b.source_id as birth_source
from persons p
join births b on b.person_id = p.id
where b.rodden_rating in ('AA', 'A') and not b.is_rectified and b.birth_time is not null;

-- Access by service key only: the tables are not exposed publicly.
alter table sources enable row level security;
alter table persons enable row level security;
alter table births  enable row level security;
alter table events  enable row level security;
