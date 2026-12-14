| Planner | Set A | Set B | Set C | Set D | Set E | Set F |
|---|---|---|---|---|---|---|
| Requests to plan / to refuse | 18 / 5 | 40 / 46 | 12 / 23 | 18 / 58 | 15 / 55 | 36 / 55 |
| Source papers | 7 | 6 | 4 | 4 | 4 | 4 |
| Baseline rule planner | 11/18; 3/5 | 20/40; 24/46 | 7/12; 15/23 | 5/18; 30/58 | 4/15; 34/55 | 16/36; 30/55 |
| Rule planner, iteration 1 | 15/18; 5/5‡ | 20/40; 25/46¶ | 7/12; 15/23 | 6/18; 32/58 | 2/15; 40/55 | 17/36; 35/55 |
| Rule planner, iteration 2 | 14/18; 5/5† | 31/40; 41/46‡ | 7/12; 16/23§ | 9/18; 34/58 | 5/15; 46/55 | 20/36; 36/55 |
| Rule planner, iteration 3 | 14/18; 5/5† | 32/40; 42/46† | 10/12; 23/23‡ | 9/18; 35/58 | 5/15; 46/55 | 23/36; 37/55 |
| Rule planner, iteration 4 (shipped) | 14/18; 5/5† | 33/40; 42/46† | 10/12; 23/23† | 18/18; 47/58‡ | 5/15; 46/55 | 23/36; 37/55 |
| Language-model planner | 14/18; 5/5 | 23/40; 46/46 | 10/12; 22/23 | 16/18; 53/58 | 14/15; 52/55 | 34/36; 46/55 |

Each cell gives requests planned exactly and requests correctly refused. †, in-distribution: the set, or a set whose repairs the version inherits, had been used to repair the planner. ‡, the set the version was derived from. §, derived without the set, but the planner's author saw the set's delivery summary while the version was being written. ¶, derived without the set, but its hash is first recorded together with its run on the set, after the set had been measured on the baseline. Unmarked cells are blind: the version's hash is recorded no later than the set's commitment and before its run on the set. The language-model planner is blind on every set. Wilson intervals, macro precision and recall and the decomposition of each plan item are in Supplementary Table S6; the same cells under the second labels are in Supplementary Table S7.
