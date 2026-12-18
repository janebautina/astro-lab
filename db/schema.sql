-- astro-lab: банк данных (Supabase / Postgres).
-- Только публичные люди. Личных данных владельца и её окружения здесь быть не должно.

create table if not exists sources (
  id            text primary key,            -- 'wikidata', 'astro-databank', ...
  url           text not null,
  license       text,                        -- как написано у источника
  terms_read_on date,                        -- без этой даты из источника ничего не загружаем
  notes         text
);

create table if not exists persons (
  id           bigint generated always as identity primary key,
  ext_key      text unique,                  -- ключ записи в первом источнике: 'ogdb:<OGID>'
  wikidata_qid text unique,                  -- общий ключ для сопоставления источников
  name         text not null,
  name_ru      text,
  sex          text,
  country      text,
  death_date   date,                         -- null = жив или неизвестно
  -- Часть выборки назначается один раз при добавлении и больше не меняется:
  -- правила подбираются на 'train', проверяются на 'holdout'.
  split        text not null check (split in ('train', 'holdout')),
  created_at   timestamptz not null default now()
);

-- У одного человека может быть несколько версий данных рождения из разных источников.
create table if not exists births (
  id             bigint generated always as identity primary key,
  person_id      bigint not null references persons(id) on delete cascade,
  source_id      text not null references sources(id),
  source_ref     text,                       -- идентификатор или адрес записи в источнике
  birth_date     date not null,
  birth_time     time,                       -- местное время; null = неизвестно
  tz_offset_min  integer,                    -- смещение от UTC в минутах на момент рождения
  time_is_ut     boolean not null default false,  -- время уже дано во всемирном времени
  coords_suspect boolean not null default false,  -- координаты вызывают сомнение, нужна проверка
  place_name     text,
  lat            double precision,
  lon            double precision,
  -- Надёжность времени по шкале Роддена: AA запись о рождении, A со слов человека или семьи,
  -- B биография, C сомнительно, DD противоречивые данные, X время неизвестно.
  rodden_rating  text check (rodden_rating in ('AA', 'A', 'B', 'C', 'DD', 'X')),
  time_origin    text,                       -- откуда время: 'свидетельство', 'со слов', ...
  is_rectified   boolean not null default false,  -- время подогнано астрологом: в опыты не идёт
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

-- Люди, годные для опытов с домами и периодами: надёжное время, не подогнанное.
drop view if exists persons_timed;
create view persons_timed as
select p.*, b.birth_date, b.birth_time, b.tz_offset_min, b.time_is_ut, b.lat, b.lon, b.coords_suspect,
       b.rodden_rating, b.source_id as birth_source
from persons p
join births b on b.person_id = p.id
where b.rodden_rating in ('AA', 'A') and not b.is_rectified and b.birth_time is not null;

-- Доступ только по служебному ключу: наружу таблицы не открыты.
alter table sources enable row level security;
alter table persons enable row level security;
alter table births  enable row level security;
alter table events  enable row level security;
