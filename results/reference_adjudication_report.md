# Reference answers labelled again under one written rule

Two independent sessions per set (r1, r2), each blind to the first label and to every planner output,
labelled every item under `RULE.md` (sha256 prefix `cdd2009a`).

## Set A

- items: 23; first labels: 18 to plan, 5 to refuse
- the two sessions agree on the decision for 23 of 23 (kappa 1.0) and on decision and module set for 20
- each session against the first label, decision and module set: r1 13, r2 16 of 23
- changed from the first label (both sessions agree on a different answer): 7; unresolved: 3; marked debatable by at least one session: 13; of which also disputed: 9; disputed (removed in the last two variants): 10
- version-2 labels: 9 to plan, 11 to refuse; upstream of an abundance table by both sessions: 0

## Set B

- items: 86; first labels: 40 to plan, 46 to refuse
- the two sessions agree on the decision for 82 of 86 (kappa 0.846) and on decision and module set for 82
- each session against the first label, decision and module set: r1 60, r2 60 of 86
- changed from the first label (both sessions agree on a different answer): 24; unresolved: 4; marked debatable by at least one session: 39; of which also disputed: 24; disputed (removed in the last two variants): 28
- version-2 labels: 14 to plan, 68 to refuse; upstream of an abundance table by both sessions: 24

## Set C

- items: 35; first labels: 12 to plan, 23 to refuse
- the two sessions agree on the decision for 33 of 35 (kappa 0.839) and on decision and module set for 33
- each session against the first label, decision and module set: r1 30, r2 32 of 35
- changed from the first label (both sessions agree on a different answer): 3; unresolved: 2; marked debatable by at least one session: 10; of which also disputed: 4; disputed (removed in the last two variants): 5
- version-2 labels: 7 to plan, 26 to refuse; upstream of an abundance table by both sessions: 16

## Set D

- items: 76; first labels: 18 to plan, 58 to refuse
- the two sessions agree on the decision for 73 of 76 (kappa 0.884) and on decision and module set for 73
- each session against the first label, decision and module set: r1 73, r2 72 of 76
- changed from the first label (both sessions agree on a different answer): 2; unresolved: 3; marked debatable by at least one session: 22; of which also disputed: 5; disputed (removed in the last two variants): 5
- version-2 labels: 15 to plan, 58 to refuse; upstream of an abundance table by both sessions: 19

## Set E

- items: 70; first labels: 15 to plan, 55 to refuse
- the two sessions agree on the decision for 68 of 70 (kappa 0.899) and on decision and module set for 68
- each session against the first label, decision and module set: r1 63, r2 64 of 70
- changed from the first label (both sessions agree on a different answer): 5; unresolved: 2; marked debatable by at least one session: 15; of which also disputed: 7; disputed (removed in the last two variants): 7
- version-2 labels: 11 to plan, 57 to refuse; upstream of an abundance table by both sessions: 29

## Set F

- items: 91; first labels: 36 to plan, 55 to refuse
- the two sessions agree on the decision for 87 of 91 (kappa 0.91) and on decision and module set for 87
- each session against the first label, decision and module set: r1 85, r2 85 of 91
- changed from the first label (both sessions agree on a different answer): 4; unresolved: 4; marked debatable by at least one session: 34; of which also disputed: 8; disputed (removed in the last two variants): 8
- version-2 labels: 36 to plan, 51 to refuse; upstream of an abundance table by both sessions: 18

## All sets

- 381 items; the two sessions agree on the decision for 366 and on decision and module set for 363; against the first label, r1 324, r2 329
- changed from the first label: 45; unresolved: 18; disputed: 63

## Every frozen run under the four variants (exact / refusal items correct)

| set | planner | first labels | version-2 labels | first, without disputed | version-2, without disputed |
|---|---|---|---|---|---|
| A | base | 11/18; 3/5 | 6/9; 4/11 | 6/8; 3/5 | 6/8; 3/5 |
| A | it1 | 15/18; 5/5 | 8/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 |
| A | it2 | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 |
| A | it3 | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 |
| A | it4 | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 |
| A | llmv0 | 14/18; 5/5 | 9/9; 5/11 | 8/8; 5/5 | 8/8; 5/5 |
| B | base | 20/40; 24/46 | 4/14; 25/68 | 3/12; 24/46 | 3/12; 24/46 |
| B | it1 | 20/40; 25/46 | 5/14; 27/68 | 4/12; 25/46 | 4/12; 25/46 |
| B | it2 | 31/40; 41/46 | 10/14; 42/68 | 9/12; 41/46 | 9/12; 41/46 |
| B | it3 | 32/40; 42/46 | 10/14; 43/68 | 9/12; 42/46 | 9/12; 42/46 |
| B | it4 | 33/40; 42/46 | 11/14; 43/68 | 10/12; 42/46 | 10/12; 42/46 |
| B | llmv0 | 23/40; 46/46 | 10/14; 55/68 | 9/12; 46/46 | 9/12; 46/46 |
| C | base | 7/12; 15/23 | 5/7; 17/26 | 5/7; 15/23 | 5/7; 15/23 |
| C | it1 | 7/12; 15/23 | 5/7; 17/26 | 5/7; 15/23 | 5/7; 15/23 |
| C | it2 | 7/12; 16/23 | 5/7; 18/26 | 5/7; 16/23 | 5/7; 16/23 |
| C | it3 | 10/12; 23/23 | 7/7; 25/26 | 7/7; 23/23 | 7/7; 23/23 |
| C | it4 | 10/12; 23/23 | 7/7; 24/26 | 7/7; 23/23 | 7/7; 23/23 |
| C | llmv0 | 10/12; 22/23 | 7/7; 24/26 | 7/7; 22/23 | 7/7; 22/23 |
| D | base | 5/18; 30/58 | 4/15; 30/58 | 3/14; 30/57 | 3/14; 30/57 |
| D | it1 | 6/18; 32/58 | 4/15; 32/58 | 3/14; 32/57 | 3/14; 32/57 |
| D | it2 | 9/18; 34/58 | 7/15; 34/58 | 6/14; 34/57 | 6/14; 34/57 |
| D | it3 | 9/18; 35/58 | 6/15; 35/58 | 6/14; 35/57 | 6/14; 35/57 |
| D | it4 | 18/18; 47/58 | 14/15; 47/58 | 14/14; 47/57 | 14/14; 47/57 |
| D | llmv0 | 16/18; 53/58 | 14/15; 53/58 | 13/14; 53/57 | 13/14; 53/57 |
| E | base | 4/15; 34/55 | 1/11; 34/57 | 1/10; 33/53 | 1/10; 33/53 |
| E | it1 | 2/15; 40/55 | 1/11; 40/57 | 1/10; 39/53 | 1/10; 39/53 |
| E | it2 | 5/15; 46/55 | 3/11; 46/57 | 3/10; 45/53 | 3/10; 45/53 |
| E | it3 | 5/15; 46/55 | 3/11; 46/57 | 3/10; 45/53 | 3/10; 45/53 |
| E | it4 | 5/15; 46/55 | 3/11; 46/57 | 3/10; 45/53 | 3/10; 45/53 |
| E | llmv0 | 14/15; 52/55 | 10/11; 51/57 | 9/10; 51/53 | 9/10; 51/53 |
| F | base | 16/36; 30/55 | 17/36; 29/51 | 14/32; 29/51 | 14/32; 29/51 |
| F | it1 | 17/36; 35/55 | 17/36; 34/51 | 15/32; 34/51 | 15/32; 34/51 |
| F | it2 | 20/36; 36/55 | 20/36; 35/51 | 18/32; 35/51 | 18/32; 35/51 |
| F | it3 | 23/36; 37/55 | 23/36; 36/51 | 21/32; 36/51 | 21/32; 36/51 |
| F | it4 | 23/36; 37/55 | 23/36; 36/51 | 21/32; 36/51 | 21/32; 36/51 |
| F | llmv0 | 34/36; 46/55 | 36/36; 46/51 | 32/32; 46/51 | 32/32; 46/51 |
