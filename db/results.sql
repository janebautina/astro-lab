-- Результаты опытов: по ним помощник решает, какими правилами можно пользоваться.
create table if not exists experiment_results (
  experiment  text not null,          -- папка в experiments/
  variant     text not null,          -- код варианта правила
  rule        text not null,
  sample      text not null check (sample in ('train', 'holdout', 'new')),
  people      integer,
  events      integer,
  observed    double precision,       -- наблюдаемая доля событий с попаданием
  expected    double precision,       -- доля при перемешанных картах
  p_value     double precision,
  threshold   double precision,       -- порог для подтверждающей проверки; null = проверка не подтверждающая
  confirmed   boolean,                -- null = проверка не подтверждающая
  primary key (experiment, variant, sample)
);
alter table experiment_results enable row level security;

insert into experiment_results values
('2026-12-17_maraka_death','V1','Смерть: управитель антардаши является маракой','train',6360,6360,0.3536,0.3567,0.7094,null,null),
('2026-12-17_maraka_death','V2','Смерть: управитель махадаши является маракой','train',6360,6360,0.3701,0.3610,0.0366,null,null),
('2026-12-17_maraka_death','V3','Смерть: оба управителя являются мараками','train',6360,6360,0.1506,0.1480,0.2693,null,null),
('2026-12-17_maraka_death','V2','Смерть: управитель махадаши является маракой','holdout',2793,2793,0.3709,0.3669,0.3116,0.05,false),
('2026-12-17_timing_rules','C1-MD','Назначение: управитель MD управляет 10-м домом или стоит в нём','train',2012,10356,0.1967,0.1887,0.1420,null,null),
('2026-12-17_timing_rules','C1-AD','Назначение: управитель AD управляет 10-м домом или стоит в нём','train',2012,10356,0.1987,0.1921,0.0926,null,null),
('2026-12-17_timing_rules','C2','Назначение: двойной транзит Юпитера и Сатурна на 10-й дом','train',2012,10356,0.3074,0.3139,0.8892,null,null),
('2026-12-17_timing_rules','C3-MD','Назначение: управитель MD управляет 10-м знаком D10 (время рождения слишком неточно, см. опыт 7)','train',2012,10356,0.1110,0.1220,0.9614,null,null),
('2026-12-17_timing_rules','C3-AD','Назначение: управитель AD управляет 10-м знаком D10 (время рождения слишком неточно, см. опыт 7)','train',2012,10356,0.1202,0.1224,0.7263,null,null),
('2026-12-17_timing_rules','M1-MD','Брак: управитель MD управляет 7-м домом или стоит в нём','train',887,1118,0.1905,0.1920,0.5723,null,null),
('2026-12-17_timing_rules','M1-AD','Брак: управитель AD управляет 7-м домом или стоит в нём','train',887,1118,0.2004,0.1971,0.4009,null,null),
('2026-12-17_timing_rules','M2','Брак: двойной транзит на 7-й дом','train',887,1118,0.3059,0.3179,0.8112,null,null),
('2026-12-17_timing_rules','M3','Брак: Юпитер в знаке управителя 7-го дома или в тригоне к нему','train',887,1118,0.2308,0.2485,0.9236,null,null),
('2026-12-17_timing_rules','B1-MD','Ребёнок: управитель MD управляет 5-м домом, стоит в нём или это Юпитер','train',985,1479,0.3137,0.3220,0.7726,null,null),
('2026-12-17_timing_rules','B1-AD','Ребёнок: управитель AD управляет 5-м домом, стоит в нём или это Юпитер','train',985,1479,0.2982,0.2904,0.2539,null,null),
('2026-12-17_timing_rules','B2','Ребёнок: двойной транзит на 5-й дом','train',985,1479,0.2819,0.3131,0.9966,null,null),
('2026-12-17_timing_rules','B3-MD','Ребёнок: управитель MD управляет лагной D7 или 5-м знаком от неё (время рождения слишком неточно, см. опыт 7)','train',985,1479,0.2306,0.2255,0.3273,null,null),
('2026-12-17_timing_rules','B3-AD','Ребёнок: управитель AD управляет лагной D7 или 5-м знаком от неё (время рождения слишком неточно, см. опыт 7)','train',985,1479,0.2508,0.2460,0.3369,null,null),
('2026-12-17_timing_rules','C1-AD','Назначение: управитель AD управляет 10-м домом или стоит в нём','holdout',875,4517,0.1999,0.2015,0.5893,0.0167,false),
('2026-12-17_timing_rules','M1-AD','Брак: управитель AD управляет 7-м домом или стоит в нём','holdout',407,501,0.2036,0.1890,0.2096,0.0167,false),
('2026-12-17_timing_rules','B1-AD','Ребёнок: управитель AD управляет 5-м домом, стоит в нём или это Юпитер','holdout',452,704,0.2798,0.2800,0.5131,0.0167,false),
('2026-12-17_pattern_scan','misfortune-AD-in-11','Несчастье: управитель AD стоит в 11-м доме','holdout',209,312,0.0641,0.0749,0.7812,0.01,false),
('2026-12-17_pattern_scan','appointment-Jupiter-lagna-1','Назначение: Юпитер транзитом в знаке лагны','holdout',875,4517,0.0928,0.0851,0.0440,0.01,false),
('2026-12-17_pattern_scan','misfortune-AD-in-1','Несчастье: управитель AD стоит в 1-м доме (ожидалось меньше)','holdout',209,312,0.0801,0.0821,0.5007,0.01,false),
('2026-12-17_pattern_scan','award-Saturn-lagna-4','Награда: Сатурн транзитом в 4-м доме (ожидалось меньше)','holdout',626,1457,0.0762,0.0852,0.1574,0.01,false),
('2026-12-17_pattern_scan','award-Saturn-lagna-5','Награда: Сатурн транзитом в 5-м доме (ожидалось меньше)','holdout',626,1457,0.0796,0.0853,0.2691,0.01,false),
('2026-12-17_jupiter_lagna_replication','appointment-Jupiter-lagna-1','Назначение: Юпитер транзитом в знаке лагны','new',403,1709,0.0866,0.0844,0.3879,0.05,false)
on conflict (experiment, variant, sample) do update set rule=excluded.rule, people=excluded.people, events=excluded.events,
  observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed;
insert into experiment_results values
('2026-12-18_adb_replication','D-AD','Смерть: управитель антардаши является маракой','train',16542,16542,0.3570,0.3590,0.7097,null,null),
('2026-12-18_adb_replication','D-MD','Смерть: управитель махадаши является маракой','train',16542,16542,0.3553,0.3629,0.9868,null,null),
('2026-12-18_adb_replication','D-BOTH','Смерть: оба управителя являются мараками','train',16542,16542,0.1456,0.1498,0.9422,null,null),
('2026-12-18_adb_replication','M1-MD','Брак: управитель MD управляет 7-м домом или стоит в нём','train',2609,3056,0.2009,0.1935,0.0980,null,null),
('2026-12-18_adb_replication','M1-AD','Брак: управитель AD управляет 7-м домом или стоит в нём','train',2609,3056,0.1999,0.1940,0.2082,null,null),
('2026-12-18_adb_replication','M2','Брак: двойной транзит на 7-й дом','train',2609,3056,0.3105,0.3165,0.7754,null,null),
('2026-12-18_adb_replication','M3','Брак: Юпитер в знаке управителя 7-го дома или в тригоне к нему','train',2609,3056,0.2471,0.2484,0.5713,null,null),
('2026-12-18_adb_replication','D-AD','Смерть: управитель антардаши является маракой','holdout',7014,7014,0.3564,0.3551,0.4115,0.025,false),
('2026-12-18_adb_replication','M1-MD','Брак: управитель MD управляет 7-м домом или стоит в нём','holdout',1120,1280,0.2125,0.1982,0.0586,0.025,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_precise_time_vargas','N-MD','Брак: управитель MD управляет лагной D9 или 7-м знаком от неё (время до минуты)','new',800,914,0.2440,0.2223,0.0343,0.0083,false),
('2026-12-18_precise_time_vargas','N-AD','Брак: управитель AD управляет лагной D9 или 7-м знаком от неё (время до минуты)','new',800,914,0.2407,0.2450,0.6301,0.0083,false),
('2026-12-18_precise_time_vargas','S-MD','Ребёнок: управитель MD управляет лагной D7 или 5-м знаком от неё (время до минуты)','new',407,649,0.2327,0.2233,0.2880,0.0083,false),
('2026-12-18_precise_time_vargas','S-AD','Ребёнок: управитель AD управляет лагной D7 или 5-м знаком от неё (время до минуты)','new',407,649,0.2357,0.2457,0.7447,0.0083,false),
('2026-12-18_precise_time_vargas','T-MD','Работа: управитель MD управляет 10-м знаком от лагны D10 (время до минуты)','new',272,354,0.1384,0.1145,0.1129,0.0083,false),
('2026-12-18_precise_time_vargas','T-AD','Работа: управитель AD управляет 10-м знаком от лагны D10 (время до минуты)','new',272,354,0.1130,0.1222,0.7255,0.0083,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_venus_marriage','VEN-normal','Брак в махадашу или антардашу Венеры, Венера не поражена','new',2224,2589,0.2858,0.2823,0.3462,0.05,false),
('2026-12-18_venus_marriage','VEN-afflicted','Брак в махадашу или антардашу Венеры, Венера поражена (для сравнения)','new',1505,1747,0.2885,0.2816,0.2529,null,null)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_marriage_mahadasha_final','M1-MD','Брак: управитель MD управляет 7-м домом или стоит в нём (новые люди)','new',728,899,0.2136,0.2042,0.2049,0.05,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_natal_scan','top20','Перебор 184 групп x 120 признаков карты: двадцать сильнейших связей на отложенной части, наименьшее p','holdout',17722,null,null,null,0.2130,0.0025,false)
on conflict (experiment, variant, sample) do update set p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people;
insert into experiment_results values
('2026-12-18_gauquelin_sectors','G1','Марс в ключевых секторах Гоклена у спортсменов (независимые люди)','new',7591,null,0.1711,0.1745,0.7871,0.0083,false),
('2026-12-18_gauquelin_sectors','G2','Марс в ключевых секторах у военных (независимые люди)','new',3101,null,0.1835,0.1745,0.0951,0.0083,false),
('2026-12-18_gauquelin_sectors','G3','Юпитер в ключевых секторах у актёров (независимые люди)','new',7550,null,0.1617,0.1670,0.8924,0.0083,false),
('2026-12-18_gauquelin_sectors','G4','Юпитер в ключевых секторах у политиков (независимые люди)','new',7194,null,0.1640,0.1669,0.7500,0.0083,false),
('2026-12-18_gauquelin_sectors','G5','Сатурн в ключевых секторах у учёных (независимые люди)','new',1611,null,0.1670,0.1667,0.4903,0.0083,false),
('2026-12-18_gauquelin_sectors','G6','Луна в ключевых секторах у писателей (независимые люди)','new',11225,null,0.1618,0.1671,0.9367,0.0083,false),
('2026-12-18_gauquelin_sectors','A1-original','Марс в ключевых секторах у спортсменов: исходная серия A1 Гоклена (для сравнения, не подтверждающая)','train',2087,null,0.2070,0.1713,0.0001,null,null)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people;
insert into experiment_results values
('2026-12-18_sade_sati','SS1','Сади-сати: тяжёлые события при жизни (смерть близкого, здоровье, преступление, развод, потеря денег)','new',3993,6073,0.2597,0.2500,0.0967,0.025,false),
('2026-12-18_sade_sati','SS2','Сади-сати: собственная смерть','new',23556,23556,0.2476,0.2497,0.7733,0.025,false),
('2026-12-18_sade_sati','divorce','Сади-сати: развод (описательно)','new',385,454,0.2841,0.2516,0.0598,null,null),
('2026-12-18_sade_sati','marriage','Сади-сати: брак (описательно, для сравнения)','new',3729,4336,0.2475,0.2478,0.5307,null,null),
('2026-12-18_sade_sati','prize','Сади-сати: премия (описательно, для сравнения)','new',1220,1498,0.2450,0.2525,0.7485,null,null)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_bazi_annual','Z1','Ба-цзы: брак в год звезды супруга','new',3729,4336,0.3526,0.3642,0.9494,0.0083,false),
('2026-12-18_bazi_annual','Z2','Ба-цзы: брак в год слияния с ветвью дня','new',3729,4336,0.0879,0.0834,0.1522,0.0083,false),
('2026-12-18_bazi_annual','Z3','Ба-цзы: брак в год противостояния ветви дня','new',3729,4336,0.0846,0.0834,0.4000,0.0083,false),
('2026-12-18_bazi_annual','Z4','Ба-цзы: тяжёлые события в год противостояния ветви дня','new',3993,6073,0.0879,0.0833,0.1236,0.0083,false),
('2026-12-18_bazi_annual','Z5','Ба-цзы: смерть в год противостояния ветви дня','new',23556,23556,0.0810,0.0833,0.9007,0.0083,false),
('2026-12-18_bazi_annual','Z6','Ба-цзы: беды и смерть в год «небо подавляет, земля противостоит»','new',25505,29579,0.0163,0.0166,0.6863,0.0083,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_bazi_luck_pillars','L1','Ба-цзы: брак в столпе удачи со звездой супруга','new',3729,4336,0.3510,0.3572,0.8645,0.0083,false),
('2026-12-18_bazi_luck_pillars','L2','Ба-цзы: брак в столпе удачи, сливающемся с ветвью дня','new',3729,4336,0.0833,0.0856,0.7506,0.0083,false),
('2026-12-18_bazi_luck_pillars','L3','Ба-цзы: брак в столпе удачи, противостоящем ветви дня','new',3729,4336,0.0754,0.0809,0.9456,0.0083,false),
('2026-12-18_bazi_luck_pillars','L4','Ба-цзы: тяжёлые события в столпе удачи, противостоящем ветви дня','new',3990,6070,0.0824,0.0828,0.5249,0.0083,false),
('2026-12-18_bazi_luck_pillars','L5','Ба-цзы: смерть в столпе удачи, противостоящем ветви дня','new',23551,23551,0.0847,0.0834,0.2308,0.0083,false),
('2026-12-18_bazi_luck_pillars','L6','Ба-цзы: беды и смерть в столпе удачи «небо подавляет, земля противостоит»','new',25496,29567,0.0175,0.0164,0.1124,0.0083,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_numerology','N1','Нумерология: брак в личный год 2 или 6','new',3715,4322,0.2323,0.2222,0.0592,0.005,false),
('2026-12-18_numerology','N2','Нумерология: смерть в личный год 9','new',23445,23445,0.1129,0.1110,0.1835,0.005,false),
('2026-12-18_numerology','N3','Нумерология: тяжёлые события в личный год 9','new',3976,6050,0.1096,0.1111,0.6284,0.005,false),
('2026-12-18_numerology','N4','Нумерология: работа и положение в личный год 1 или 8','new',1324,1673,0.2194,0.2218,0.6040,0.005,false),
('2026-12-18_numerology','N5','Нумерология: премия в личный год 8','new',1216,1494,0.0897,0.1111,0.9967,0.005,false),
('2026-12-18_numerology','N6','Нумерология: ребёнок в личный год 3 или 6','new',1084,1695,0.2106,0.2224,0.8898,0.005,false),
('2026-12-18_numerology','P1','Нумерология: число жизненного пути 1 у политиков','new',8062,null,0.1123,0.1111,0.3710,0.005,false),
('2026-12-18_numerology','P2','Нумерология: число жизненного пути 3 у актёров','new',8596,null,0.1104,0.1111,0.5863,0.005,false),
('2026-12-18_numerology','P3','Нумерология: число жизненного пути 7 у учёных','new',2921,null,0.1099,0.1109,0.5799,0.005,false),
('2026-12-18_numerology','P4','Нумерология: число жизненного пути 8 у предпринимателей','new',4778,null,0.1116,0.1110,0.4603,0.005,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_nine_palaces','K1','Девять дворцов: брак в год дворца 4 или 7','new',3729,4336,0.2184,0.2141,0.1458,0.01,false),
('2026-12-18_nine_palaces','K2','Девять дворцов: смерть в год дворца 1 или 5','new',23556,23556,0.2215,0.2231,0.8131,0.01,false),
('2026-12-18_nine_palaces','K3','Девять дворцов: тяжёлые события в год дворца 1 или 5','new',3993,6073,0.2238,0.2284,0.8937,0.01,false),
('2026-12-18_nine_palaces','K4','Девять дворцов: работа и положение в год дворца 3 или 6','new',1334,1685,0.2214,0.2290,0.8842,0.01,false),
('2026-12-18_nine_palaces','K5','Девять дворцов: премия в год дворца 9','new',1220,1498,0.1021,0.1062,0.7949,0.01,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_western','W1','Западная астрология: брак при транзите Юпитера у Венеры или десцендента','new',3729,4336,0.0830,0.0866,0.8104,0.0056,false),
('2026-12-18_western','W2','Западная астрология: смерть при напряжённом аспекте Сатурна к Солнцу или Луне','new',23556,23556,0.2122,0.2096,0.1570,0.0056,false),
('2026-12-18_western','W3','Западная астрология: тяжёлые события при напряжённом аспекте Сатурна к Солнцу или Луне','new',3993,6073,0.2085,0.2098,0.5936,0.0056,false),
('2026-12-18_western','W4','Западная астрология: работа и положение при транзите Юпитера у MC или Солнца','new',1334,1685,0.0944,0.0862,0.1290,0.0056,false),
('2026-12-18_western','W5','Западная астрология: премия при транзите Юпитера у MC или Солнца','new',1220,1498,0.0968,0.0865,0.0973,0.0056,false),
('2026-12-18_western','H1','Западная астрология: Марс в доме 1 или 10 у спортсменов','new',9047,null,0.1721,0.1723,0.5266,0.0056,false),
('2026-12-18_western','H2','Западная астрология: Марс в доме 1 или 10 у военных','new',3913,null,0.1722,0.1738,0.6104,0.0056,false),
('2026-12-18_western','H3','Западная астрология: Юпитер в доме 1 или 10 у политиков','new',8062,null,0.1693,0.1681,0.3905,0.0056,false),
('2026-12-18_western','H4','Западная астрология: Сатурн в доме 1 или 10 у учёных','new',2921,null,0.1630,0.1672,0.7401,0.0056,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_birth_month_control','C1','Положительный контроль: футболисты с 1960 года, рождение в январе-марте','new',778,null,0.2416,0.2424,0.5338,0.025,false),
('2026-12-18_birth_month_control','C2','Положительный контроль: хоккеисты с 1960 года, рождение в январе-марте','new',175,null,0.2971,0.2449,0.0609,0.025,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people;
insert into experiment_results values
('2026-12-18_registered_replication','R1','Зарегистрировано на OSF. Нумерология: брак в личный год 2 или 6','new',2213,2680,0.2082,0.2218,0.9531,0.0100,false),
('2026-12-18_registered_replication','R2','Зарегистрировано на OSF. Нумерология: смерть в личный год 9','new',13676,13676,0.1132,0.1111,0.2205,0.0100,false),
('2026-12-18_registered_replication','R3','Зарегистрировано на OSF. Нумерология: награда в личный год 8','new',2235,5081,0.1238,0.1111,0.0045,0.0100,true),
('2026-12-18_registered_replication','R4','Зарегистрировано на OSF. Ба-цзы: смерть в год столкновения ветви года с ветвью дня','new',13676,13676,0.0852,0.0834,0.2342,0.0100,false),
('2026-12-18_registered_replication','R5','Зарегистрировано на OSF. Западная астрология: смерть при напряжённом аспекте Сатурна к Солнцу','new',13676,13676,0.1099,0.1111,0.6720,0.0100,false),
('2026-12-18_registered_grid_ogdb','G1','Зарегистрировано на OSF. Сади-сати: смерть','new',9153,9153,0.2489,0.2503,0.6291,0.0033,false),
('2026-12-18_registered_grid_ogdb','G2','Зарегистрировано на OSF. Сади-сати: беды','new',700,1043,0.2454,0.2527,0.6824,0.0033,false),
('2026-12-18_registered_grid_ogdb','G3','Зарегистрировано на OSF. Ба-цзы: брак в год слияния ветви года с ветвью дня','new',1294,1619,0.0852,0.0834,0.4131,0.0033,false),
('2026-12-18_registered_grid_ogdb','G4','Зарегистрировано на OSF. Ба-цзы: беды в год столкновения ветвей','new',700,1043,0.0901,0.0837,0.2513,0.0033,false),
('2026-12-18_registered_grid_ogdb','G5','Зарегистрировано на OSF. Западная астрология: брак при транзите Юпитера у Венеры или десцендента','new',1294,1619,0.0939,0.0867,0.1672,0.0033,false),
('2026-12-18_registered_grid_ogdb','G6','Зарегистрировано на OSF. Западная астрология: беды при напряжённом аспекте Сатурна к Солнцу или Луне','new',700,1043,0.2186,0.2121,0.3192,0.0033,false),
('2026-12-18_registered_grid_ogdb','G7','Зарегистрировано на OSF. Западная астрология: назначение при транзите Юпитера у MC или Солнца','new',2887,14873,0.0860,0.0871,0.6722,0.0033,false),
('2026-12-18_registered_grid_ogdb','G8','Зарегистрировано на OSF. Западная астрология: награда при транзите Юпитера у MC или Солнца','new',2021,4785,0.0834,0.0868,0.7868,0.0033,false),
('2026-12-18_registered_grid_ogdb','G9','Зарегистрировано на OSF. Нумерология: рождение ребёнка в личный год 3 или 6','new',1437,2183,0.2199,0.2226,0.6277,0.0033,false),
('2026-12-18_registered_grid_ogdb','G10','Зарегистрировано на OSF. Нумерология: назначение в личный год 1 или 8','new',2887,14873,0.2259,0.2222,0.1488,0.0033,false),
('2026-12-18_registered_grid_ogdb','G11','Зарегистрировано на OSF. Нумерология: беды в личный год 9','new',700,1043,0.0930,0.1120,0.9721,0.0033,false),
('2026-12-18_registered_grid_ogdb','C1','Зарегистрировано на OSF. Нумерология: число пути 1 у политиков','new',2136,null,0.1081,0.1110,0.6755,0.0033,false),
('2026-12-18_registered_grid_ogdb','C2','Зарегистрировано на OSF. Нумерология: число пути 3 у актёров','new',1825,null,0.1041,0.1110,0.8391,0.0033,false),
('2026-12-18_registered_grid_ogdb','C3','Зарегистрировано на OSF. Нумерология: число пути 7 у учёных','new',1207,null,0.1077,0.1109,0.6523,0.0033,false),
('2026-12-18_registered_grid_ogdb','C4','Зарегистрировано на OSF. Нумерология: число пути 8 у руководителей','new',687,null,0.1208,0.1112,0.2246,0.0033,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_registered_award_year8','A1','Зарегистрировано на OSF. Нумерология: награда в личный год 8, третья выборка (Wikidata)','new',255896,456977,0.1109,0.1111,0.6870,0.01,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
