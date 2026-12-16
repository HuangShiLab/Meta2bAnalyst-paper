| Planner | Set A | Set B | Set C | Set D | Set E | Set F | Set G | Set H |
|---|---|---|---|---|---|---|---|---|
| Requests to plan / to refuse | 18 / 5 | 40 / 46 | 12 / 23 | 18 / 58 | 15 / 55 | 36 / 55 | 15 / 27 | 17 / 50 |
| Sources | 7 (6 papers + 1 review) | 6 | 4 | 4 | 4 | 4 | 4 | 4 |
| Baseline rule planner | 11/18; 3/5 | 20/40; 24/46 | 7/12; 15/23 | 5/18; 30/58 | 4/15; 34/55 | 16/36; 30/55 | 11/15; 16/27 | 9/17; 37/50 |
| Rule planner, iteration 1 | 15/18; 5/5‡ | 20/40; 25/46† | 7/12; 15/23 | 6/18; 32/58 | 2/15; 40/55 | 17/36; 35/55 | 11/15; 22/27 | 8/17; 37/50 |
| Rule planner, iteration 2 | 14/18; 5/5† | 31/40; 41/46‡ | 7/12; 16/23¶§ | 9/18; 34/58 | 5/15; 46/55 | 20/36; 36/55 | 12/15; 23/27 | 10/17; 42/50 |
| Rule planner, iteration 3 | 14/18; 5/5† | 32/40; 42/46† | 10/12; 23/23‡ | 9/18; 35/58¶ | 5/15; 46/55 | 23/36; 37/55 | 12/15; 23/27 | 11/17; 42/50 |
| Rule planner, iteration 4 (rule mode) | 14/18; 5/5† | 33/40; 42/46† | 10/12; 23/23† | 18/18; 47/58‡ | 5/15; 46/55 | 23/36; 37/55 | 13/15; 24/27 | 11/17; 42/50 |
| Language-model planner, prompt v0 | 14/18; 5/5† | 23/40; 46/46† | 10/12; 22/23† | 16/18; 53/58† | 14/15; 52/55† | 34/36; 46/55 | 13/15; 25/27 | 16/17; 48/50 |
| Language-model planner, prompt v1 (repaired from set F) | 8/18; 5/5† | 27/40; 45/46† | 8/12; 23/23† | 16/18; 53/58† | 13/15; 51/55† | 34/36; 51/55‡ | 13/15; 27/27 | 16/17; 48/50 |

Each cell gives requests planned exactly and requests correctly refused. Unmarked cells are blind: the planner (its source, or its prompt file) is evidenced in a commit earlier than the one that holds the set's items. †, not blind: the planner is first evidenced after the set's items were committed (the set, or a set whose repairs the version inherits, had been used to repair it; or, for the language-model planner, the prompt was committed after the set existed). ‡, the set the version was repaired from. ¶, qualified: the planner's hash is recorded in the same commit as the set's items, before its run. §, qualified and a delivery summary of the set was seen while the version was being written. Only unmarked cells enter the strictly blind readings. Wilson intervals, macro precision and recall and the decomposition of each plan item are in Supplementary Table {{T:cells}}; the same cells under the second labels are in Supplementary Table {{T:cells_labels}}; the status of every cell with its times is derived in Supplementary Table {{T:timeline}}.
