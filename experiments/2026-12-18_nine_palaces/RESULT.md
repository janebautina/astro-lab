# Experiment 18. The Nine Palaces method: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 18.12.2026 according to `PREREG.md` without deviations. Code: `run.py`, `astro/bazi.py`. People: 52,928; 10,000 permutations.

## Conclusion

None of the five tests passed the threshold p < 0.01. The smallest p is 0.1458.

## Table

| Test | People | Events | Observed proportion | Under permutations | Difference | Std. deviation | p |
|---|---|---|---|---|---|---|---|
| K1. Marriage: palace 4 or 7 | 3729 | 4336 | 0.2184 | 0.2141 | +0.0044 | 0.0040 | 0.1458 |
| K2. Death: palace 1 or 5 | 23556 | 23556 | 0.2215 | 0.2231 | −0.0016 | 0.0018 | 0.8131 |
| K3. Hardship events: palace 1 or 5 | 3993 | 6073 | 0.2238 | 0.2284 | −0.0046 | 0.0038 | 0.8937 |
| K4. Job and position: palace 3 or 6 | 1334 | 1685 | 0.2214 | 0.2290 | −0.0076 | 0.0066 | 0.8842 |
| K5. Prize: palace 9 | 1220 | 1498 | 0.1021 | 0.1062 | −0.0041 | 0.0053 | 0.7949 |

## Proportions of events by palace (observed / under permutations)

| Event | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Marriage | 0.1165 / 0.1200 | 0.1098 / 0.1083 | 0.1105 / 0.1130 | 0.1155 / 0.1103 | 0.1033 / 0.1081 | 0.1079 / 0.1063 | 0.1029 / 0.1037 | 0.1158 / 0.1134 | 0.1179 / 0.1168 |
| Death | 0.1085 / 0.1094 | 0.1138 / 0.1129 | 0.1103 / 0.1121 | 0.1112 / 0.1085 | 0.1130 / 0.1136 | 0.1126 / 0.1130 | 0.1108 / 0.1104 | 0.1081 / 0.1089 | 0.1118 / 0.1111 |
| Hardship events | 0.1115 / 0.1131 | 0.1118 / 0.1117 | 0.1107 / 0.1094 | 0.1052 / 0.1061 | 0.1123 / 0.1153 | 0.1181 / 0.1120 | 0.1111 / 0.1133 | 0.1093 / 0.1100 | 0.1100 / 0.1090 |
| Job and position | 0.1062 / 0.1104 | 0.1252 / 0.1209 | 0.1104 / 0.1184 | 0.1128 / 0.1065 | 0.1134 / 0.1167 | 0.1110 / 0.1106 | 0.1056 / 0.1035 | 0.1039 / 0.1052 | 0.1116 / 0.1078 |
| Prize | 0.1155 / 0.1137 | 0.1095 / 0.1110 | 0.1148 / 0.1161 | 0.1222 / 0.1149 | 0.1055 / 0.1086 | 0.1155 / 0.1167 | 0.1041 / 0.1061 | 0.1108 / 0.1067 | 0.1021 / 0.1062 |

## How to read this

- **Dangerous years (palaces 1 and 5).** Deaths and hardship events in them are not more numerous but slightly fewer than expected.
- **Year of fame (palace 9).** There are fewer prizes in it than on average.
- **Marriage** gave the only difference in the direction of the tradition (+0.0044, p = 0.1458).

## What this experiment tests and what it does not

The palace is determined almost entirely by age: a person's star passes through the nine palaces in nine years, starting from the centre in the year of birth. The control preserves age. Therefore the experiment shows: the count of years by the Nine Palaces method adds nothing beyond ordinary age. It is not possible on these data to distinguish "people marry more often in this palace" from "people marry more often at 26", and this is a property of the method itself: it gives one and the same prediction to all people of the same age.

## Limitations

- Only the annual star was tested; monthly stars and directions were not tested.
- The count without regard to sex was taken. The Chinese gua count for women runs differently.
- The methods qi men dun jia and zi wei dou shu were not tested.
