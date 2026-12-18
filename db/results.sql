-- Experiment results: the assistant uses them to decide which rules may be used.
create table if not exists experiment_results (
  experiment  text not null,          -- folder in experiments/
  variant     text not null,          -- rule variant code
  rule        text not null,
  sample      text not null check (sample in ('train', 'holdout', 'new')),
  people      integer,
  events      integer,
  observed    double precision,       -- observed share of events with a hit
  expected    double precision,       -- share with shuffled charts
  p_value     double precision,
  threshold   double precision,       -- threshold for a confirmatory test; null = the test is not confirmatory
  confirmed   boolean,                -- null = the test is not confirmatory
  primary key (experiment, variant, sample)
);
alter table experiment_results enable row level security;

insert into experiment_results values
('2026-12-17_maraka_death','V1','Death: the antardasha ruler is a maraka','train',6360,6360,0.3536,0.3567,0.7094,null,null),
('2026-12-17_maraka_death','V2','Death: the mahadasha ruler is a maraka','train',6360,6360,0.3701,0.3610,0.0366,null,null),
('2026-12-17_maraka_death','V3','Death: both rulers are marakas','train',6360,6360,0.1506,0.1480,0.2693,null,null),
('2026-12-17_maraka_death','V2','Death: the mahadasha ruler is a maraka','holdout',2793,2793,0.3709,0.3669,0.3116,0.05,false),
('2026-12-17_timing_rules','C1-MD','Appointment: the MD ruler rules the 10th house or is placed in it','train',2012,10356,0.1967,0.1887,0.1420,null,null),
('2026-12-17_timing_rules','C1-AD','Appointment: the AD ruler rules the 10th house or is placed in it','train',2012,10356,0.1987,0.1921,0.0926,null,null),
('2026-12-17_timing_rules','C2','Appointment: double transit of Jupiter and Saturn on the 10th house','train',2012,10356,0.3074,0.3139,0.8892,null,null),
('2026-12-17_timing_rules','C3-MD','Appointment: the MD ruler rules the 10th sign of D10 (birth time too imprecise, see experiment 7)','train',2012,10356,0.1110,0.1220,0.9614,null,null),
('2026-12-17_timing_rules','C3-AD','Appointment: the AD ruler rules the 10th sign of D10 (birth time too imprecise, see experiment 7)','train',2012,10356,0.1202,0.1224,0.7263,null,null),
('2026-12-17_timing_rules','M1-MD','Marriage: the MD ruler rules the 7th house or is placed in it','train',887,1118,0.1905,0.1920,0.5723,null,null),
('2026-12-17_timing_rules','M1-AD','Marriage: the AD ruler rules the 7th house or is placed in it','train',887,1118,0.2004,0.1971,0.4009,null,null),
('2026-12-17_timing_rules','M2','Marriage: double transit on the 7th house','train',887,1118,0.3059,0.3179,0.8112,null,null),
('2026-12-17_timing_rules','M3','Marriage: Jupiter in the sign of the 7th house ruler or in trine to it','train',887,1118,0.2308,0.2485,0.9236,null,null),
('2026-12-17_timing_rules','B1-MD','Child: the MD ruler rules the 5th house, is placed in it, or is Jupiter','train',985,1479,0.3137,0.3220,0.7726,null,null),
('2026-12-17_timing_rules','B1-AD','Child: the AD ruler rules the 5th house, is placed in it, or is Jupiter','train',985,1479,0.2982,0.2904,0.2539,null,null),
('2026-12-17_timing_rules','B2','Child: double transit on the 5th house','train',985,1479,0.2819,0.3131,0.9966,null,null),
('2026-12-17_timing_rules','B3-MD','Child: the MD ruler rules the D7 lagna or the 5th sign from it (birth time too imprecise, see experiment 7)','train',985,1479,0.2306,0.2255,0.3273,null,null),
('2026-12-17_timing_rules','B3-AD','Child: the AD ruler rules the D7 lagna or the 5th sign from it (birth time too imprecise, see experiment 7)','train',985,1479,0.2508,0.2460,0.3369,null,null),
('2026-12-17_timing_rules','C1-AD','Appointment: the AD ruler rules the 10th house or is placed in it','holdout',875,4517,0.1999,0.2015,0.5893,0.0167,false),
('2026-12-17_timing_rules','M1-AD','Marriage: the AD ruler rules the 7th house or is placed in it','holdout',407,501,0.2036,0.1890,0.2096,0.0167,false),
('2026-12-17_timing_rules','B1-AD','Child: the AD ruler rules the 5th house, is placed in it, or is Jupiter','holdout',452,704,0.2798,0.2800,0.5131,0.0167,false),
('2026-12-17_pattern_scan','misfortune-AD-in-11','Misfortune: the AD ruler is placed in the 11th house','holdout',209,312,0.0641,0.0749,0.7812,0.01,false),
('2026-12-17_pattern_scan','appointment-Jupiter-lagna-1','Appointment: Jupiter transiting the lagna sign','holdout',875,4517,0.0928,0.0851,0.0440,0.01,false),
('2026-12-17_pattern_scan','misfortune-AD-in-1','Misfortune: the AD ruler is placed in the 1st house (fewer expected)','holdout',209,312,0.0801,0.0821,0.5007,0.01,false),
('2026-12-17_pattern_scan','award-Saturn-lagna-4','Award: Saturn transiting the 4th house (fewer expected)','holdout',626,1457,0.0762,0.0852,0.1574,0.01,false),
('2026-12-17_pattern_scan','award-Saturn-lagna-5','Award: Saturn transiting the 5th house (fewer expected)','holdout',626,1457,0.0796,0.0853,0.2691,0.01,false),
('2026-12-17_jupiter_lagna_replication','appointment-Jupiter-lagna-1','Appointment: Jupiter transiting the lagna sign','new',403,1709,0.0866,0.0844,0.3879,0.05,false)
on conflict (experiment, variant, sample) do update set rule=excluded.rule, people=excluded.people, events=excluded.events,
  observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed;
insert into experiment_results values
('2026-12-18_adb_replication','D-AD','Death: the antardasha ruler is a maraka','train',16542,16542,0.3570,0.3590,0.7097,null,null),
('2026-12-18_adb_replication','D-MD','Death: the mahadasha ruler is a maraka','train',16542,16542,0.3553,0.3629,0.9868,null,null),
('2026-12-18_adb_replication','D-BOTH','Death: both rulers are marakas','train',16542,16542,0.1456,0.1498,0.9422,null,null),
('2026-12-18_adb_replication','M1-MD','Marriage: the MD ruler rules the 7th house or is placed in it','train',2609,3056,0.2009,0.1935,0.0980,null,null),
('2026-12-18_adb_replication','M1-AD','Marriage: the AD ruler rules the 7th house or is placed in it','train',2609,3056,0.1999,0.1940,0.2082,null,null),
('2026-12-18_adb_replication','M2','Marriage: double transit on the 7th house','train',2609,3056,0.3105,0.3165,0.7754,null,null),
('2026-12-18_adb_replication','M3','Marriage: Jupiter in the sign of the 7th house ruler or in trine to it','train',2609,3056,0.2471,0.2484,0.5713,null,null),
('2026-12-18_adb_replication','D-AD','Death: the antardasha ruler is a maraka','holdout',7014,7014,0.3564,0.3551,0.4115,0.025,false),
('2026-12-18_adb_replication','M1-MD','Marriage: the MD ruler rules the 7th house or is placed in it','holdout',1120,1280,0.2125,0.1982,0.0586,0.025,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_precise_time_vargas','N-MD','Marriage: the MD ruler rules the D9 lagna or the 7th sign from it (time to the minute)','new',800,914,0.2440,0.2223,0.0343,0.0083,false),
('2026-12-18_precise_time_vargas','N-AD','Marriage: the AD ruler rules the D9 lagna or the 7th sign from it (time to the minute)','new',800,914,0.2407,0.2450,0.6301,0.0083,false),
('2026-12-18_precise_time_vargas','S-MD','Child: the MD ruler rules the D7 lagna or the 5th sign from it (time to the minute)','new',407,649,0.2327,0.2233,0.2880,0.0083,false),
('2026-12-18_precise_time_vargas','S-AD','Child: the AD ruler rules the D7 lagna or the 5th sign from it (time to the minute)','new',407,649,0.2357,0.2457,0.7447,0.0083,false),
('2026-12-18_precise_time_vargas','T-MD','Work: the MD ruler rules the 10th sign from the D10 lagna (time to the minute)','new',272,354,0.1384,0.1145,0.1129,0.0083,false),
('2026-12-18_precise_time_vargas','T-AD','Work: the AD ruler rules the 10th sign from the D10 lagna (time to the minute)','new',272,354,0.1130,0.1222,0.7255,0.0083,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_venus_marriage','VEN-normal','Marriage in the mahadasha or antardasha of Venus, Venus not afflicted','new',2224,2589,0.2858,0.2823,0.3462,0.05,false),
('2026-12-18_venus_marriage','VEN-afflicted','Marriage in the mahadasha or antardasha of Venus, Venus afflicted (for comparison)','new',1505,1747,0.2885,0.2816,0.2529,null,null)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_marriage_mahadasha_final','M1-MD','Marriage: the MD ruler rules the 7th house or is placed in it (new people)','new',728,899,0.2136,0.2042,0.2049,0.05,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_natal_scan','top20','Scan of 184 groups x 120 chart features: the twenty strongest associations on the holdout part, smallest p','holdout',17722,null,null,null,0.2130,0.0025,false)
on conflict (experiment, variant, sample) do update set p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people;
insert into experiment_results values
('2026-12-18_gauquelin_sectors','G1','Mars in the Gauquelin key sectors for athletes (independent people)','new',7591,null,0.1711,0.1745,0.7871,0.0083,false),
('2026-12-18_gauquelin_sectors','G2','Mars in the key sectors for military men (independent people)','new',3101,null,0.1835,0.1745,0.0951,0.0083,false),
('2026-12-18_gauquelin_sectors','G3','Jupiter in the key sectors for actors (independent people)','new',7550,null,0.1617,0.1670,0.8924,0.0083,false),
('2026-12-18_gauquelin_sectors','G4','Jupiter in the key sectors for politicians (independent people)','new',7194,null,0.1640,0.1669,0.7500,0.0083,false),
('2026-12-18_gauquelin_sectors','G5','Saturn in the key sectors for scientists (independent people)','new',1611,null,0.1670,0.1667,0.4903,0.0083,false),
('2026-12-18_gauquelin_sectors','G6','Moon in the key sectors for writers (independent people)','new',11225,null,0.1618,0.1671,0.9367,0.0083,false),
('2026-12-18_gauquelin_sectors','A1-original','Mars in the key sectors for athletes: Gauquelin''s original series A1 (for comparison, not confirmatory)','train',2087,null,0.2070,0.1713,0.0001,null,null)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people;
insert into experiment_results values
('2026-12-18_sade_sati','SS1','Sade Sati: hard events during life (death of a close person, health, crime, divorce, loss of money)','new',3993,6073,0.2597,0.2500,0.0967,0.025,false),
('2026-12-18_sade_sati','SS2','Sade Sati: own death','new',23556,23556,0.2476,0.2497,0.7733,0.025,false),
('2026-12-18_sade_sati','divorce','Sade Sati: divorce (descriptive)','new',385,454,0.2841,0.2516,0.0598,null,null),
('2026-12-18_sade_sati','marriage','Sade Sati: marriage (descriptive, for comparison)','new',3729,4336,0.2475,0.2478,0.5307,null,null),
('2026-12-18_sade_sati','prize','Sade Sati: prize (descriptive, for comparison)','new',1220,1498,0.2450,0.2525,0.7485,null,null)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_bazi_annual','Z1','BaZi: marriage in a year of the spouse star','new',3729,4336,0.3526,0.3642,0.9494,0.0083,false),
('2026-12-18_bazi_annual','Z2','BaZi: marriage in a year combining with the day branch','new',3729,4336,0.0879,0.0834,0.1522,0.0083,false),
('2026-12-18_bazi_annual','Z3','BaZi: marriage in a year clashing with the day branch','new',3729,4336,0.0846,0.0834,0.4000,0.0083,false),
('2026-12-18_bazi_annual','Z4','BaZi: hard events in a year clashing with the day branch','new',3993,6073,0.0879,0.0833,0.1236,0.0083,false),
('2026-12-18_bazi_annual','Z5','BaZi: death in a year clashing with the day branch','new',23556,23556,0.0810,0.0833,0.9007,0.0083,false),
('2026-12-18_bazi_annual','Z6','BaZi: misfortunes and death in a "heaven controls, earth clashes" year','new',25505,29579,0.0163,0.0166,0.6863,0.0083,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_bazi_luck_pillars','L1','BaZi: marriage in a luck pillar with the spouse star','new',3729,4336,0.3510,0.3572,0.8645,0.0083,false),
('2026-12-18_bazi_luck_pillars','L2','BaZi: marriage in a luck pillar combining with the day branch','new',3729,4336,0.0833,0.0856,0.7506,0.0083,false),
('2026-12-18_bazi_luck_pillars','L3','BaZi: marriage in a luck pillar clashing with the day branch','new',3729,4336,0.0754,0.0809,0.9456,0.0083,false),
('2026-12-18_bazi_luck_pillars','L4','BaZi: hard events in a luck pillar clashing with the day branch','new',3990,6070,0.0824,0.0828,0.5249,0.0083,false),
('2026-12-18_bazi_luck_pillars','L5','BaZi: death in a luck pillar clashing with the day branch','new',23551,23551,0.0847,0.0834,0.2308,0.0083,false),
('2026-12-18_bazi_luck_pillars','L6','BaZi: misfortunes and death in a "heaven controls, earth clashes" luck pillar','new',25496,29567,0.0175,0.0164,0.1124,0.0083,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_numerology','N1','Numerology: marriage in personal year 2 or 6','new',3715,4322,0.2323,0.2222,0.0592,0.005,false),
('2026-12-18_numerology','N2','Numerology: death in personal year 9','new',23445,23445,0.1129,0.1110,0.1835,0.005,false),
('2026-12-18_numerology','N3','Numerology: hard events in personal year 9','new',3976,6050,0.1096,0.1111,0.6284,0.005,false),
('2026-12-18_numerology','N4','Numerology: work and position in personal year 1 or 8','new',1324,1673,0.2194,0.2218,0.6040,0.005,false),
('2026-12-18_numerology','N5','Numerology: prize in personal year 8','new',1216,1494,0.0897,0.1111,0.9967,0.005,false),
('2026-12-18_numerology','N6','Numerology: child in personal year 3 or 6','new',1084,1695,0.2106,0.2224,0.8898,0.005,false),
('2026-12-18_numerology','P1','Numerology: life path number 1 for politicians','new',8062,null,0.1123,0.1111,0.3710,0.005,false),
('2026-12-18_numerology','P2','Numerology: life path number 3 for actors','new',8596,null,0.1104,0.1111,0.5863,0.005,false),
('2026-12-18_numerology','P3','Numerology: life path number 7 for scientists','new',2921,null,0.1099,0.1109,0.5799,0.005,false),
('2026-12-18_numerology','P4','Numerology: life path number 8 for entrepreneurs','new',4778,null,0.1116,0.1110,0.4603,0.005,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_nine_palaces','K1','Nine palaces: marriage in a year of palace 4 or 7','new',3729,4336,0.2184,0.2141,0.1458,0.01,false),
('2026-12-18_nine_palaces','K2','Nine palaces: death in a year of palace 1 or 5','new',23556,23556,0.2215,0.2231,0.8131,0.01,false),
('2026-12-18_nine_palaces','K3','Nine palaces: hard events in a year of palace 1 or 5','new',3993,6073,0.2238,0.2284,0.8937,0.01,false),
('2026-12-18_nine_palaces','K4','Nine palaces: work and position in a year of palace 3 or 6','new',1334,1685,0.2214,0.2290,0.8842,0.01,false),
('2026-12-18_nine_palaces','K5','Nine palaces: prize in a year of palace 9','new',1220,1498,0.1021,0.1062,0.7949,0.01,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_western','W1','Western astrology: marriage during a Jupiter transit at Venus or the descendant','new',3729,4336,0.0830,0.0866,0.8104,0.0056,false),
('2026-12-18_western','W2','Western astrology: death during a hard aspect of Saturn to the Sun or Moon','new',23556,23556,0.2122,0.2096,0.1570,0.0056,false),
('2026-12-18_western','W3','Western astrology: hard events during a hard aspect of Saturn to the Sun or Moon','new',3993,6073,0.2085,0.2098,0.5936,0.0056,false),
('2026-12-18_western','W4','Western astrology: work and position during a Jupiter transit at the MC or the Sun','new',1334,1685,0.0944,0.0862,0.1290,0.0056,false),
('2026-12-18_western','W5','Western astrology: prize during a Jupiter transit at the MC or the Sun','new',1220,1498,0.0968,0.0865,0.0973,0.0056,false),
('2026-12-18_western','H1','Western astrology: Mars in house 1 or 10 for athletes','new',9047,null,0.1721,0.1723,0.5266,0.0056,false),
('2026-12-18_western','H2','Western astrology: Mars in house 1 or 10 for military men','new',3913,null,0.1722,0.1738,0.6104,0.0056,false),
('2026-12-18_western','H3','Western astrology: Jupiter in house 1 or 10 for politicians','new',8062,null,0.1693,0.1681,0.3905,0.0056,false),
('2026-12-18_western','H4','Western astrology: Saturn in house 1 or 10 for scientists','new',2921,null,0.1630,0.1672,0.7401,0.0056,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_birth_month_control','C1','Positive control: football players born since 1960, birth in January-March','new',778,null,0.2416,0.2424,0.5338,0.025,false),
('2026-12-18_birth_month_control','C2','Positive control: ice hockey players born since 1960, birth in January-March','new',175,null,0.2971,0.2449,0.0609,0.025,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people;
insert into experiment_results values
('2026-12-18_registered_replication','R1','Registered on OSF. Numerology: marriage in personal year 2 or 6','new',2213,2680,0.2082,0.2218,0.9531,0.0100,false),
('2026-12-18_registered_replication','R2','Registered on OSF. Numerology: death in personal year 9','new',13676,13676,0.1132,0.1111,0.2205,0.0100,false),
('2026-12-18_registered_replication','R3','Registered on OSF. Numerology: award in personal year 8','new',2235,5081,0.1238,0.1111,0.0045,0.0100,true),
('2026-12-18_registered_replication','R4','Registered on OSF. BaZi: death in a year when the year branch clashes with the day branch','new',13676,13676,0.0852,0.0834,0.2342,0.0100,false),
('2026-12-18_registered_replication','R5','Registered on OSF. Western astrology: death during a hard aspect of Saturn to the Sun','new',13676,13676,0.1099,0.1111,0.6720,0.0100,false),
('2026-12-18_registered_grid_ogdb','G1','Registered on OSF. Sade Sati: death','new',9153,9153,0.2489,0.2503,0.6291,0.0033,false),
('2026-12-18_registered_grid_ogdb','G2','Registered on OSF. Sade Sati: misfortunes','new',700,1043,0.2454,0.2527,0.6824,0.0033,false),
('2026-12-18_registered_grid_ogdb','G3','Registered on OSF. BaZi: marriage in a year when the year branch combines with the day branch','new',1294,1619,0.0852,0.0834,0.4131,0.0033,false),
('2026-12-18_registered_grid_ogdb','G4','Registered on OSF. BaZi: misfortunes in a year of clashing branches','new',700,1043,0.0901,0.0837,0.2513,0.0033,false),
('2026-12-18_registered_grid_ogdb','G5','Registered on OSF. Western astrology: marriage during a Jupiter transit at Venus or the descendant','new',1294,1619,0.0939,0.0867,0.1672,0.0033,false),
('2026-12-18_registered_grid_ogdb','G6','Registered on OSF. Western astrology: misfortunes during a hard aspect of Saturn to the Sun or Moon','new',700,1043,0.2186,0.2121,0.3192,0.0033,false),
('2026-12-18_registered_grid_ogdb','G7','Registered on OSF. Western astrology: appointment during a Jupiter transit at the MC or the Sun','new',2887,14873,0.0860,0.0871,0.6722,0.0033,false),
('2026-12-18_registered_grid_ogdb','G8','Registered on OSF. Western astrology: award during a Jupiter transit at the MC or the Sun','new',2021,4785,0.0834,0.0868,0.7868,0.0033,false),
('2026-12-18_registered_grid_ogdb','G9','Registered on OSF. Numerology: birth of a child in personal year 3 or 6','new',1437,2183,0.2199,0.2226,0.6277,0.0033,false),
('2026-12-18_registered_grid_ogdb','G10','Registered on OSF. Numerology: appointment in personal year 1 or 8','new',2887,14873,0.2259,0.2222,0.1488,0.0033,false),
('2026-12-18_registered_grid_ogdb','G11','Registered on OSF. Numerology: misfortunes in personal year 9','new',700,1043,0.0930,0.1120,0.9721,0.0033,false),
('2026-12-18_registered_grid_ogdb','C1','Registered on OSF. Numerology: path number 1 for politicians','new',2136,null,0.1081,0.1110,0.6755,0.0033,false),
('2026-12-18_registered_grid_ogdb','C2','Registered on OSF. Numerology: path number 3 for actors','new',1825,null,0.1041,0.1110,0.8391,0.0033,false),
('2026-12-18_registered_grid_ogdb','C3','Registered on OSF. Numerology: path number 7 for scientists','new',1207,null,0.1077,0.1109,0.6523,0.0033,false),
('2026-12-18_registered_grid_ogdb','C4','Registered on OSF. Numerology: path number 8 for executives','new',687,null,0.1208,0.1112,0.2246,0.0033,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_registered_award_year8','A1','Registered on OSF. Numerology: award in personal year 8, third sample (Wikidata)','new',255896,456977,0.1109,0.1111,0.6870,0.01,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
insert into experiment_results values
('2026-12-18_registered_wikidata_dates','W1','Registered on OSF. Numerology: death in personal year 9 (Wikidata)','new',1854883,1854883,0.1109,0.1111,0.8003,0.00417,false),
('2026-12-18_registered_wikidata_dates','W2','Registered on OSF. Numerology: marriage in personal year 2 or 6 (Wikidata)','new',156283,175593,0.2211,0.2222,0.8683,0.00417,false),
('2026-12-18_registered_wikidata_dates','W3','Registered on OSF. Numerology: birth of a child in personal year 3 or 6 (Wikidata)','new',245139,467503,0.2230,0.2222,0.0822,0.00417,false),
('2026-12-18_registered_wikidata_dates','W4','Registered on OSF. Four Pillars: marriage, year branch in six-harmony with day branch (Wikidata)','new',104051,113445,0.0842,0.0834,0.1520,0.00417,false),
('2026-12-18_registered_wikidata_dates','W5','Registered on OSF. Four Pillars: death, year branch clashes with day branch (Wikidata)','new',1707327,1707327,0.0829,0.0833,0.9784,0.00417,false),
('2026-12-18_registered_wikidata_dates','W6','Registered on OSF. Nine Star Ki: marriage, palace 4 or 7 (Wikidata)','new',104051,113445,0.2189,0.2176,0.0531,0.00417,false),
('2026-12-18_registered_wikidata_dates','W7','Registered on OSF. Nine Star Ki: death, palace 1 or 5 (Wikidata)','new',1707327,1707327,0.2226,0.2225,0.2947,0.00417,false),
('2026-12-18_registered_wikidata_dates','W8','Registered on OSF. Nine Star Ki: award, palace 9 (Wikidata)','new',64908,98322,0.1092,0.1091,0.4392,0.00417,false),
('2026-12-18_registered_wikidata_dates','W9','Registered on OSF. Jyotish: death in Sade Sati (Wikidata)','new',151539,151539,0.2491,0.2500,0.7921,0.00417,false),
('2026-12-18_registered_wikidata_dates','W10','Registered on OSF. Western: death, Saturn in hard aspect to natal Sun (Wikidata)','new',1707327,1707327,0.1113,0.1111,0.2222,0.00417,false),
('2026-12-18_registered_wikidata_dates','W11','Registered on OSF. Western: marriage, Jupiter within 8 deg of natal Venus (Wikidata)','new',104051,113445,0.0443,0.0445,0.6294,0.00417,false),
('2026-12-18_registered_wikidata_dates','W12','Registered on OSF. Western: award, Jupiter within 8 deg of natal Sun (Wikidata)','new',64908,98322,0.0448,0.0446,0.3779,0.00417,false)
on conflict (experiment, variant, sample) do update set observed=excluded.observed, expected=excluded.expected, p_value=excluded.p_value, threshold=excluded.threshold, confirmed=excluded.confirmed, people=excluded.people, events=excluded.events;
