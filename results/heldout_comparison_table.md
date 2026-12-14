| Set | Items | Language | Sources | Baseline: exact (95% CI) | macro-F1 | refusals | Iteration 1: exact (95% CI) | macro-F1 | refusals | Iteration 2: exact (95% CI) | macro-F1 | refusals | Iteration 3: exact (95% CI) | macro-F1 | refusals | Iteration 4: exact (95% CI) | macro-F1 | refusals |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Development benchmark | 46 module / 4 refusal | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
| Held-out set A | 18 module / 5 refusal | en 16, zh 7 | – | 11/18 (0.386–0.797) | 0.693 | 3/5 | 15/18 (0.608–0.942)† | 0.945 | 5/5 | 14/18 (0.548–0.91)† | 0.926 | 5/5 | 14/18 (0.548–0.91)† | 0.926 | 5/5 | 14/18 (0.548–0.91)† | 0.926 | 5/5 |
| Held-out set B | 40 module / 46 refusal | en 43, zh 43 | 6 | 20/40 (0.352–0.648) | 0.699 | 24/46 | 20/40 (0.352–0.648) | 0.682 | 25/46 | 31/40 (0.625–0.877)† | 0.875 | 41/46 | 32/40 (0.652–0.895)† | 0.883 | 42/46 | 33/40 (0.68–0.913)† | 0.908 | 42/46 |
| Held-out set C | 12 module / 23 refusal | en 17, zh 18 | 4 | 7/12 (0.32–0.807) | 0.639 | 15/23 | 7/12 (0.32–0.807) | 0.639 | 15/23 | 7/12 (0.32–0.807) | 0.681 | 16/23 | 10/12 (0.552–0.953)† | 0.833 | 23/23 | 10/12 (0.552–0.953)† | 0.833 | 23/23 |
| Held-out set D | 18 module / 58 refusal | en 38, zh 38 | 4 | 5/18 (0.125–0.509) | 0.470 | 30/58 | 6/18 (0.163–0.563) | 0.489 | 32/58 | 9/18 (0.29–0.71) | 0.574 | 34/58 | 9/18 (0.29–0.71) | 0.537 | 35/58 | 18/18 (0.824–1.0)† | 1.000 | 47/58 |
| Held-out set E | 15 module / 55 refusal | en 35, zh 35 | 4 | 4/15 (0.109–0.52) | 0.429 | 34/55 | 2/15 (0.037–0.379) | 0.385 | 40/55 | 5/15 (0.152–0.583) | 0.496 | 46/55 | 5/15 (0.152–0.583) | 0.496 | 46/55 | 5/15 (0.152–0.583) | 0.496 | 46/55 |

† in-distribution: the set had been used to repair the planner before this version was frozen. Unmarked cells are blind: the version was frozen before the set's first run. The development benchmark has no pre-fix column: it is the set the planner was tuned on.

| Planner version | Blind sets | Blind: exact | Blind: refusals | In-distribution sets | In-distribution: exact | In-distribution: refusals |
|---|---|---|---|---|---|---|
| Baseline | ABCDE | 47/103 | 106/187 | – | – | – |
| Iteration 1 | BCDE | 35/85 | 112/182 | A | 15/18 | 5/5 |
| Iteration 2 | CDE | 21/45 | 96/136 | AB | 45/58 | 46/51 |
| Iteration 3 | DE | 14/33 | 81/113 | ABC | 56/70 | 70/74 |
| Iteration 4 | E | 5/15 | 46/55 | ABCD | 75/88 | 117/132 |

Rule mode and production mode (LLM endpoint disabled) agree on 1450 of 1450 set × version × item results.

| Planner–registry parity probes | All probes | Module names, English | Module names, Chinese | Registry-description terms | Unrequested plans among failed probes |
|---|---|---|---|---|---|
| Baseline | 165/204 | 64/65 | 59/65 | 42/74 | 35/39 |
| Iteration 1 | 201/204 | 65/65 | 65/65 | 71/74 | 0/3 |
| Iteration 2 | 201/204 | 65/65 | 65/65 | 71/74 | 0/3 |
| Iteration 3 | 201/204 | 65/65 | 65/65 | 71/74 | 0/3 |
| Iteration 4 | 201/204 | 65/65 | 65/65 | 71/74 | 0/3 |
