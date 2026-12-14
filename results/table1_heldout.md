| Set | Papers | Items to plan / to refuse | Baseline | Iteration 1 | Iteration 2 | Iteration 3 | Iteration 4 |
|---|---|---|---|---|---|---|---|
| set A | 6+1 | 18 / 5 | 11/18; 3/5 | 15/18; 5/5† | 14/18; 5/5† | 14/18; 5/5† | 14/18; 5/5† |
| set B | 6 | 40 / 46 | 20/40; 24/46 | 20/40; 25/46 | 31/40; 41/46† | 32/40; 42/46† | 33/40; 42/46† |
| set C | 4 | 12 / 23 | 7/12; 15/23 | 7/12; 15/23 | 7/12; 16/23 | 10/12; 23/23† | 10/12; 23/23† |
| set D | 4 | 18 / 58 | 5/18; 30/58 | 6/18; 32/58 | 9/18; 34/58 | 9/18; 35/58 | 18/18; 47/58† |
| set E | 4 | 15 / 55 | 4/15; 34/55 | 2/15; 40/55 | 6/15; 46/55 | 6/15; 46/55 | 5/15; 46/55 |

Pooled over the sets that were blind for the version, and over the sets it had been repaired on:

| | Blind sets | Blind: exact | Blind: refusals | Repaired on | In-distribution: exact | In-distribution: refusals |
|---|---|---|---|---|---|---|
| Baseline | A, B, C, D, E | 47/103 | 106/187 | – | – | – |
| Iter. 1 | B, C, D, E | 35/85 | 112/182 | A | 15/18 | 5/5 |
| Iter. 2 | C, D, E | 22/45 | 96/136 | A, B | 45/58 | 46/51 |
| Iter. 3 | D, E | 15/33 | 81/113 | A, B, C | 56/70 | 70/74 |
| Iter. 4 | E | 5/15 | 46/55 | A, B, C, D | 75/88 | 117/132 |

Each cell gives requests planned exactly / requests correctly refused. †, in-distribution: the set had been used to repair the planner before the version was frozen (set A for every version after iteration 1, which inherit its repairs). Unmarked cells are blind: the version was frozen and hashed before the set's first run. Rule mode and production mode with the LLM endpoint disabled agreed on 1450 of 1450 set × version × request results; 95% intervals are in Supplementary Table S3.
