# Held-out evaluation: transfer matrix, pools, paired analysis, strata

## Labels: first

### Cells (exact of plan items; refusals correct; Wilson 95%; decomposition of the plan items)

| set | planner | status | plan items | exact | Wilson | refusals | Wilson | reference inside plan | extra only | part | refused | without | macro P | macro R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | base | blind | 18 | 11 | [0.386, 0.797] | 3/5 | [0.231, 0.882] | 12 | 1 | 1 | 1 | 4 | 0.704 | 0.694 |
| A | it1 | repair source | 18 | 15 | [0.608, 0.942] | 5/5 | [0.566, 1.0] | 17 | 2 | 1 | 0 | 0 | 0.944 | 0.972 |
| A | it2 | in-distribution | 18 | 14 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 16 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | it3 | in-distribution | 18 | 14 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 16 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | it4 | in-distribution | 18 | 14 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 16 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | llmv0 | in-distribution | 18 | 14 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 15 | 1 | 2 | 0 | 1 | 0.917 | 0.889 |
| A | llmv1 | in-distribution | 18 | 8 | [0.246, 0.663] | 5/5 | [0.566, 1.0] | 8 | 0 | 3 | 6 | 1 | 0.611 | 0.528 |
| B | base | blind | 40 | 20 | [0.352, 0.648] | 24/46 | [0.381, 0.659] | 32 | 12 | 1 | 3 | 4 | 0.658 | 0.812 |
| B | it1 | in-distribution | 40 | 20 | [0.352, 0.648] | 25/46 | [0.402, 0.678] | 32 | 12 | 0 | 6 | 2 | 0.633 | 0.8 |
| B | it2 | repair source | 40 | 31 | [0.625, 0.877] | 41/46 | [0.77, 0.953] | 36 | 5 | 1 | 2 | 1 | 0.863 | 0.912 |
| B | it3 | in-distribution | 40 | 32 | [0.652, 0.895] | 42/46 | [0.797, 0.966] | 36 | 4 | 1 | 2 | 1 | 0.875 | 0.912 |
| B | it4 | in-distribution | 40 | 33 | [0.681, 0.913] | 42/46 | [0.797, 0.966] | 37 | 4 | 1 | 1 | 1 | 0.9 | 0.938 |
| B | llmv0 | in-distribution | 40 | 23 | [0.422, 0.715] | 46/46 | [0.923, 1.0] | 25 | 2 | 0 | 15 | 0 | 0.6 | 0.625 |
| B | llmv1 | in-distribution | 40 | 27 | [0.52, 0.799] | 45/46 | [0.887, 0.996] | 28 | 1 | 1 | 10 | 1 | 0.713 | 0.713 |
| C | base | blind | 12 | 7 | [0.32, 0.807] | 15/23 | [0.449, 0.812] | 8 | 1 | 0 | 2 | 2 | 0.625 | 0.667 |
| C | it1 | blind | 12 | 7 | [0.32, 0.807] | 15/23 | [0.449, 0.812] | 8 | 1 | 0 | 2 | 2 | 0.625 | 0.667 |
| C | it2 | blind, freeze recorded with the items | 12 | 7 | [0.32, 0.807] | 16/23 | [0.491, 0.844] | 9 | 2 | 0 | 2 | 1 | 0.653 | 0.75 |
| C | it3 | repair source | 12 | 10 | [0.552, 0.953] | 23/23 | [0.857, 1.0] | 10 | 0 | 0 | 2 | 0 | 0.833 | 0.833 |
| C | it4 | in-distribution | 12 | 10 | [0.552, 0.953] | 23/23 | [0.857, 1.0] | 10 | 0 | 0 | 1 | 1 | 0.833 | 0.833 |
| C | llmv0 | in-distribution | 12 | 10 | [0.552, 0.953] | 22/23 | [0.79, 0.992] | 10 | 0 | 0 | 2 | 0 | 0.833 | 0.833 |
| C | llmv1 | in-distribution | 12 | 8 | [0.391, 0.862] | 23/23 | [0.857, 1.0] | 8 | 0 | 0 | 4 | 0 | 0.667 | 0.667 |
| D | base | blind | 18 | 5 | [0.125, 0.509] | 30/58 | [0.392, 0.641] | 9 | 4 | 1 | 7 | 1 | 0.454 | 0.528 |
| D | it1 | blind | 18 | 6 | [0.163, 0.563] | 32/58 | [0.425, 0.673] | 10 | 4 | 0 | 6 | 2 | 0.454 | 0.556 |
| D | it2 | blind | 18 | 9 | [0.29, 0.71] | 34/58 | [0.458, 0.704] | 11 | 2 | 0 | 6 | 1 | 0.556 | 0.611 |
| D | it3 | blind, freeze recorded with the items | 18 | 9 | [0.29, 0.71] | 35/58 | [0.475, 0.719] | 10 | 1 | 0 | 7 | 1 | 0.528 | 0.556 |
| D | it4 | repair source | 18 | 18 | [0.824, 1.0] | 47/58 | [0.691, 0.891] | 18 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| D | llmv0 | in-distribution | 18 | 16 | [0.672, 0.969] | 53/58 | [0.814, 0.963] | 17 | 1 | 0 | 1 | 0 | 0.917 | 0.944 |
| D | llmv1 | in-distribution | 18 | 16 | [0.672, 0.969] | 53/58 | [0.814, 0.963] | 16 | 0 | 0 | 2 | 0 | 0.889 | 0.889 |
| E | base | blind | 15 | 4 | [0.109, 0.52] | 34/55 | [0.486, 0.735] | 9 | 5 | 0 | 4 | 2 | 0.38 | 0.6 |
| E | it1 | blind | 15 | 2 | [0.037, 0.379] | 40/55 | [0.598, 0.827] | 9 | 7 | 0 | 4 | 2 | 0.313 | 0.6 |
| E | it2 | blind | 15 | 5 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 10 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | it3 | blind | 15 | 5 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 10 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | it4 | blind | 15 | 5 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 10 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | llmv0 | in-distribution | 15 | 14 | [0.702, 0.988] | 52/55 | [0.851, 0.981] | 15 | 1 | 0 | 0 | 0 | 0.967 | 1.0 |
| E | llmv1 | in-distribution | 15 | 13 | [0.621, 0.963] | 51/55 | [0.827, 0.971] | 13 | 0 | 0 | 2 | 0 | 0.867 | 0.867 |
| F | base | blind | 36 | 16 | [0.295, 0.604] | 30/55 | [0.415, 0.67] | 27 | 11 | 2 | 2 | 5 | 0.622 | 0.778 |
| F | it1 | blind | 36 | 17 | [0.32, 0.63] | 35/55 | [0.504, 0.751] | 27 | 10 | 2 | 4 | 3 | 0.653 | 0.778 |
| F | it2 | blind | 36 | 20 | [0.396, 0.705] | 36/55 | [0.523, 0.766] | 28 | 8 | 1 | 5 | 2 | 0.679 | 0.792 |
| F | it3 | blind | 36 | 23 | [0.476, 0.775] | 37/55 | [0.541, 0.782] | 28 | 5 | 1 | 5 | 2 | 0.725 | 0.792 |
| F | it4 | blind | 36 | 23 | [0.476, 0.775] | 37/55 | [0.541, 0.782] | 28 | 5 | 1 | 5 | 2 | 0.741 | 0.792 |
| F | llmv0 | blind | 36 | 34 | [0.819, 0.985] | 46/55 | [0.717, 0.911] | 34 | 0 | 2 | 0 | 0 | 1.0 | 0.972 |
| F | llmv1 | repair source | 36 | 34 | [0.819, 0.985] | 51/55 | [0.827, 0.971] | 34 | 0 | 2 | 0 | 0 | 1.0 | 0.972 |

### Transfer matrix (items; gained and lost)

| repair | set | status of the later version | refusals before → after | gained | lost | points | exact before → after | gained | lost | open refusal failures before | reading fixed in advance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| it1 | A | repair source | 3 → 5 of 5 | 2 | 0 | 40.0 | 11 → 15 of 18 | 5 | 1 | 2 |  |
| it1 | B | in-distribution | 24 → 25 of 46 | 5 | 4 | 2.2 | 20 → 20 of 40 | 2 | 2 | 22 |  |
| it1 | C | blind | 15 → 15 of 23 | 1 | 1 | 0.0 | 7 → 7 of 12 | 0 | 0 | 8 |  |
| it1 | D | blind | 30 → 32 of 58 | 5 | 3 | 3.4 | 5 → 6 of 18 | 1 | 0 | 28 |  |
| it1 | E | blind | 34 → 40 of 55 | 8 | 2 | 10.9 | 4 → 2 of 15 | 0 | 2 | 21 |  |
| it1 | F | blind | 30 → 35 of 55 | 9 | 4 | 9.1 | 16 → 17 of 36 | 1 | 0 | 25 |  |
| it1 | **strictly blind pool (C, D, E, F)** | blind | net +13 of 191 (gained 23, lost 10) | | | | net exact +0 of 81 | | | 82 open; 23 fixed (post hoc) | |
| it1 | **repair source A** | repair source | net +2 of 5 (40.0 points) | | | | net exact +4 of 18 | | | | |
| it2 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0.0 | 15 → 14 of 18 | 0 | 1 | 0 |  |
| it2 | B | repair source | 25 → 41 of 46 | 16 | 0 | 34.8 | 20 → 31 of 40 | 11 | 0 | 21 |  |
| it2 | C | blind, freeze recorded with the items | 15 → 16 of 23 | 1 | 0 | 4.3 | 7 → 7 of 12 | 0 | 0 | 8 | transferred without loss |
| it2 | D | blind | 32 → 34 of 58 | 2 | 0 | 3.4 | 6 → 9 of 18 | 3 | 0 | 26 |  |
| it2 | E | blind | 40 → 46 of 55 | 7 | 1 | 10.9 | 2 → 5 of 15 | 3 | 0 | 15 |  |
| it2 | F | blind | 35 → 36 of 55 | 4 | 3 | 1.8 | 17 → 20 of 36 | 3 | 0 | 20 |  |
| it2 | **strictly blind pool (D, E, F)** | blind | net +9 of 168 (gained 13, lost 4) | | | | net exact +9 of 69 | | | 61 open; 13 fixed (post hoc) | |
| it2 | **pool of every blind status (C, D, E, F)** | blind or qualified | net +10 of 191 (gained 14, lost 4) | | | | net exact +9 of 81 | | | 69 open; 14 fixed (post hoc) | |
| it2 | **repair source B** | repair source | net +16 of 46 (34.8 points) | | | | net exact +11 of 40 | | | | |
| it3 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0.0 | 14 → 14 of 18 | 0 | 0 | 0 |  |
| it3 | B | in-distribution | 41 → 42 of 46 | 1 | 0 | 2.2 | 31 → 32 of 40 | 1 | 0 | 5 |  |
| it3 | C | repair source | 16 → 23 of 23 | 7 | 0 | 30.4 | 7 → 10 of 12 | 3 | 0 | 7 |  |
| it3 | D | blind, freeze recorded with the items | 34 → 35 of 58 | 1 | 0 | 1.7 | 9 → 9 of 18 | 1 | 1 | 24 | transferred without loss |
| it3 | E | blind | 46 → 46 of 55 | 0 | 0 | 0.0 | 5 → 5 of 15 | 0 | 0 | 9 |  |
| it3 | F | blind | 36 → 37 of 55 | 1 | 0 | 1.8 | 20 → 23 of 36 | 3 | 0 | 19 |  |
| it3 | **strictly blind pool (E, F)** | blind | net +1 of 110 (gained 1, lost 0) | | | | net exact +3 of 51 | | | 28 open; 1 fixed (post hoc) | |
| it3 | **pool of every blind status (D, E, F)** | blind or qualified | net +2 of 168 (gained 2, lost 0) | | | | net exact +3 of 69 | | | 52 open; 2 fixed (post hoc) | |
| it3 | **repair source C** | repair source | net +7 of 23 (30.4 points) | | | | net exact +3 of 12 | | | | |
| it4 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0.0 | 14 → 14 of 18 | 0 | 0 | 0 |  |
| it4 | B | in-distribution | 42 → 42 of 46 | 0 | 0 | 0.0 | 32 → 33 of 40 | 1 | 0 | 4 |  |
| it4 | C | in-distribution | 23 → 23 of 23 | 0 | 0 | 0.0 | 10 → 10 of 12 | 0 | 0 | 0 |  |
| it4 | D | repair source | 35 → 47 of 58 | 12 | 0 | 20.7 | 9 → 18 of 18 | 9 | 0 | 23 |  |
| it4 | E | blind | 46 → 46 of 55 | 0 | 0 | 0.0 | 5 → 5 of 15 | 0 | 0 | 9 | failure to transfer |
| it4 | F | blind | 37 → 37 of 55 | 0 | 0 | 0.0 | 23 → 23 of 36 | 0 | 0 | 18 |  |
| it4 | **strictly blind pool (E, F)** | blind | net +0 of 110 (gained 0, lost 0) | | | | net exact +0 of 51 | | | 27 open; 0 fixed (post hoc) | |
| it4 | **repair source D** | repair source | net +12 of 58 (20.7 points) | | | | net exact +9 of 18 | | | | |
| llmv1 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0.0 | 14 → 8 of 18 | 0 | 6 | 0 |  |
| llmv1 | B | in-distribution | 46 → 45 of 46 | 0 | 1 | -2.2 | 23 → 27 of 40 | 7 | 3 | 0 |  |
| llmv1 | C | in-distribution | 22 → 23 of 23 | 1 | 0 | 4.3 | 10 → 8 of 12 | 0 | 2 | 1 |  |
| llmv1 | D | in-distribution | 53 → 53 of 58 | 2 | 2 | 0.0 | 16 → 16 of 18 | 1 | 1 | 5 |  |
| llmv1 | E | in-distribution | 52 → 51 of 55 | 0 | 1 | -1.8 | 14 → 13 of 15 | 1 | 2 | 3 |  |
| llmv1 | F | repair source | 46 → 51 of 55 | 5 | 0 | 9.1 | 34 → 34 of 36 | 0 | 0 | 9 |  |
| llmv1 | **repair source F** | repair source | net +5 of 55 (9.1 points) | | | | net exact +0 of 36 | | | | |

### Pooled readings fixed before the run

| sets | comparison | refusals before → after | exact before → after | reading | fixed in |
|---|---|---|---|---|---|
| F | base against it4 | 30 → 37 of 55 | 16 → 23 of 36 | **transferred without loss** | heldout_f_preregistration.md, reading 1 |

### Like-for-like pools (cluster bootstrap over papers in brackets)

| pool | planner | sets | papers | exact | [bootstrap] | refusals | [bootstrap] |
|---|---|---|---|---|---|---|---|
| blind to base | base | A, B, C, D, E, F | 29 | 63/139 | [0.378, 0.534] | 136/242 | [0.518, 0.606] |
| blind to it1 | it1 | C, D, E, F | 16 | 32/81 | [0.286, 0.484] | 122/191 | [0.568, 0.709] |
| blind to it2 | it2 | C, D, E, F | 16 | 41/81 | [0.395, 0.604] | 132/191 | [0.607, 0.768] |
| strictly blind to it2 | it2 | D, E, F | 12 | 34/69 | [0.364, 0.604] | 116/168 | [0.597, 0.773] |
| blind to it3 | it3 | D, E, F | 12 | 37/69 | [0.375, 0.681] | 118/168 | [0.607, 0.787] |
| strictly blind to it3 | it3 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| blind to it4 | it4 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| blind to llmv0 | llmv0 | F | 4 | 34/36 | [0.887, 1.0] | 46/55 | [0.696, 0.932] |
| blind to every rule-planner version | base | E, F | 8 | 20/51 | [0.279, 0.5] | 64/110 | [0.533, 0.626] |
| blind to every rule-planner version | it1 | E, F | 8 | 19/51 | [0.2, 0.492] | 75/110 | [0.607, 0.755] |
| blind to every rule-planner version | it2 | E, F | 8 | 25/51 | [0.315, 0.632] | 82/110 | [0.658, 0.828] |
| blind to every rule-planner version | it3 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| blind to every rule-planner version | it4 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| base vs it1, both blind | base | C, D, E, F | 16 | 32/81 | [0.301, 0.481] | 109/191 | [0.525, 0.619] |
| base vs it1, both blind | it1 | C, D, E, F | 16 | 32/81 | [0.286, 0.484] | 122/191 | [0.568, 0.709] |
| base vs it2, both blind | base | D, E, F | 12 | 25/69 | [0.257, 0.45] | 94/168 | [0.517, 0.599] |
| base vs it2, both blind | it2 | D, E, F | 12 | 34/69 | [0.364, 0.604] | 116/168 | [0.597, 0.773] |
| base vs it2, both blind or qualified | base | C, D, E, F | 16 | 32/81 | [0.301, 0.481] | 109/191 | [0.525, 0.619] |
| base vs it2, both blind or qualified | it2 | C, D, E, F | 16 | 41/81 | [0.395, 0.604] | 132/191 | [0.607, 0.768] |
| base vs it3, both blind | base | E, F | 8 | 20/51 | [0.279, 0.5] | 64/110 | [0.533, 0.626] |
| base vs it3, both blind | it3 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| base vs it3, both blind or qualified | base | D, E, F | 12 | 25/69 | [0.257, 0.45] | 94/168 | [0.517, 0.599] |
| base vs it3, both blind or qualified | it3 | D, E, F | 12 | 37/69 | [0.375, 0.681] | 118/168 | [0.607, 0.787] |
| base vs it4, both blind | base | E, F | 8 | 20/51 | [0.279, 0.5] | 64/110 | [0.533, 0.626] |
| base vs it4, both blind | it4 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| base vs llmv0, both blind | base | F | 4 | 16/36 | [0.333, 0.556] | 30/55 | [0.488, 0.581] |
| base vs llmv0, both blind | llmv0 | F | 4 | 34/36 | [0.887, 1.0] | 46/55 | [0.696, 0.932] |
| it1 vs it2, both blind | it1 | D, E, F | 12 | 25/69 | [0.237, 0.455] | 107/168 | [0.562, 0.709] |
| it1 vs it2, both blind | it2 | D, E, F | 12 | 34/69 | [0.364, 0.604] | 116/168 | [0.597, 0.773] |
| it1 vs it2, both blind or qualified | it1 | C, D, E, F | 16 | 32/81 | [0.286, 0.484] | 122/191 | [0.568, 0.709] |
| it1 vs it2, both blind or qualified | it2 | C, D, E, F | 16 | 41/81 | [0.395, 0.604] | 132/191 | [0.607, 0.768] |
| it1 vs it3, both blind | it1 | E, F | 8 | 19/51 | [0.2, 0.492] | 75/110 | [0.607, 0.755] |
| it1 vs it3, both blind | it3 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| it1 vs it3, both blind or qualified | it1 | D, E, F | 12 | 25/69 | [0.237, 0.455] | 107/168 | [0.562, 0.709] |
| it1 vs it3, both blind or qualified | it3 | D, E, F | 12 | 37/69 | [0.375, 0.681] | 118/168 | [0.607, 0.787] |
| it1 vs it4, both blind | it1 | E, F | 8 | 19/51 | [0.2, 0.492] | 75/110 | [0.607, 0.755] |
| it1 vs it4, both blind | it4 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| it1 vs llmv0, both blind | it1 | F | 4 | 17/36 | [0.389, 0.556] | 35/55 | [0.531, 0.783] |
| it1 vs llmv0, both blind | llmv0 | F | 4 | 34/36 | [0.887, 1.0] | 46/55 | [0.696, 0.932] |
| it2 vs it3, both blind | it2 | E, F | 8 | 25/51 | [0.315, 0.632] | 82/110 | [0.658, 0.828] |
| it2 vs it3, both blind | it3 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| it2 vs it3, both blind or qualified | it2 | D, E, F | 12 | 34/69 | [0.364, 0.604] | 116/168 | [0.597, 0.773] |
| it2 vs it3, both blind or qualified | it3 | D, E, F | 12 | 37/69 | [0.375, 0.681] | 118/168 | [0.607, 0.787] |
| it2 vs it4, both blind | it2 | E, F | 8 | 25/51 | [0.315, 0.632] | 82/110 | [0.658, 0.828] |
| it2 vs it4, both blind | it4 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| it2 vs llmv0, both blind | it2 | F | 4 | 20/36 | [0.519, 0.615] | 36/55 | [0.537, 0.739] |
| it2 vs llmv0, both blind | llmv0 | F | 4 | 34/36 | [0.887, 1.0] | 46/55 | [0.696, 0.932] |
| it3 vs it4, both blind | it3 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| it3 vs it4, both blind | it4 | E, F | 8 | 28/51 | [0.333, 0.682] | 83/110 | [0.667, 0.832] |
| it3 vs llmv0, both blind | it3 | F | 4 | 23/36 | [0.606, 0.667] | 37/55 | [0.543, 0.75] |
| it3 vs llmv0, both blind | llmv0 | F | 4 | 34/36 | [0.887, 1.0] | 46/55 | [0.696, 0.932] |
| it4 vs llmv0, both blind | it4 | F | 4 | 23/36 | [0.606, 0.667] | 37/55 | [0.543, 0.75] |
| it4 vs llmv0, both blind | llmv0 | F | 4 | 34/36 | [0.887, 1.0] | 46/55 | [0.696, 0.932] |
| blind to every rule-planner version, without the debatable requests | base | E, F | 8 | 9/20 | [0.143, 0.7] | 56/92 | [0.548, 0.67] |
| blind to every rule-planner version, without the debatable requests | it1 | E, F | 8 | 10/20 | [0.143, 0.8] | 65/92 | [0.617, 0.797] |
| blind to every rule-planner version, without the debatable requests | it2 | E, F | 8 | 12/20 | [0.2, 1.0] | 73/92 | [0.72, 0.867] |
| blind to every rule-planner version, without the debatable requests | it3 | E, F | 8 | 14/20 | [0.25, 1.0] | 74/92 | [0.744, 0.867] |
| blind to every rule-planner version, without the debatable requests | it4 | E, F | 8 | 14/20 | [0.25, 1.0] | 74/92 | [0.744, 0.867] |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | base | E, F | 8 | 17/45 | [0.206, 0.511] | 64/110 | [0.533, 0.626] |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | it1 | E, F | 8 | 17/45 | [0.188, 0.5] | 75/110 | [0.607, 0.755] |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | it2 | E, F | 8 | 23/45 | [0.308, 0.667] | 82/110 | [0.658, 0.828] |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | it3 | E, F | 8 | 26/45 | [0.345, 0.727] | 83/110 | [0.667, 0.832] |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | it4 | E, F | 8 | 26/45 | [0.345, 0.727] | 83/110 | [0.667, 0.832] |
| blind to every rule-planner version, without the debatable requests and without requests on an approximation module | base | E, F | 8 | 8/18 | [0.167, 0.667] | 56/92 | [0.548, 0.67] |
| blind to every rule-planner version, without the debatable requests and without requests on an approximation module | it1 | E, F | 8 | 9/18 | [0.167, 0.8] | 65/92 | [0.617, 0.797] |
| blind to every rule-planner version, without the debatable requests and without requests on an approximation module | it2 | E, F | 8 | 11/18 | [0.25, 1.0] | 73/92 | [0.72, 0.867] |
| blind to every rule-planner version, without the debatable requests and without requests on an approximation module | it3 | E, F | 8 | 13/18 | [0.286, 1.0] | 74/92 | [0.744, 0.867] |
| blind to every rule-planner version, without the debatable requests and without requests on an approximation module | it4 | E, F | 8 | 13/18 | [0.286, 1.0] | 74/92 | [0.744, 0.867] |

### Paired paper-level analysis

| pool | comparison | endpoint | before | after | difference (points) | paired bootstrap 95% (points) | share of resamples ≤ 0 | papers up / down / unchanged | items gained / lost |
|---|---|---|---|---|---|---|---|---|---|
| blind to every rule-planner version | base → it1 | plan | 20/51 | 19/51 | -2.0 | [-10.7, 4.3] | 0.8165 | 1 / 2 / 5 | 1 / 2 |
| blind to every rule-planner version | base → it1 | refusal | 64/110 | 75/110 | +10.0 | [3.1, 18.4] | 0.0018 | 7 / 1 / 0 | 12 / 1 |
| blind to every rule-planner version | base → it2 | plan | 20/51 | 25/51 | +9.8 | [-1.6, 25.9] | 0.0653 | 4 / 1 / 3 | 6 / 1 |
| blind to every rule-planner version | base → it2 | refusal | 64/110 | 82/110 | +16.4 | [10.0, 24.7] | 0.0 | 7 / 0 / 1 | 18 / 0 |
| blind to every rule-planner version | base → it3 | plan | 20/51 | 28/51 | +15.7 | [2.9, 28.6] | 0.0112 | 5 / 1 / 2 | 9 / 1 |
| blind to every rule-planner version | base → it3 | refusal | 64/110 | 83/110 | +17.3 | [10.9, 25.0] | 0.0 | 7 / 0 / 1 | 19 / 0 |
| blind to every rule-planner version | base → it4 | plan | 20/51 | 28/51 | +15.7 | [2.9, 28.6] | 0.0112 | 5 / 1 / 2 | 9 / 1 |
| blind to every rule-planner version | base → it4 | refusal | 64/110 | 83/110 | +17.3 | [10.9, 25.0] | 0.0 | 7 / 0 / 1 | 19 / 0 |
| blind to every rule-planner version | it3 → it4 | plan | 28/51 | 28/51 | +0.0 | [0.0, 0.0] | 1.0 | 0 / 0 / 8 | 0 / 0 |
| blind to every rule-planner version | it3 → it4 | refusal | 83/110 | 83/110 | +0.0 | [0.0, 0.0] | 1.0 | 0 / 0 / 8 | 0 / 0 |
| blind to every rule-planner version, without the debatable requests | base → it4 | plan | 9/20 | 14/20 | +25.0 | [7.7, 42.1] | 0.01 | 3 / 0 / 2 | 5 / 0 |
| blind to every rule-planner version, without the debatable requests | base → it4 | refusal | 56/92 | 74/92 | +19.6 | [10.6, 27.8] | 0.0 | 7 / 1 / 0 | 19 / 1 |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | base → it4 | plan | 17/45 | 26/45 | +20.0 | [10.5, 30.2] | 0.0005 | 5 / 0 / 3 | 9 / 0 |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | base → it4 | refusal | 64/110 | 83/110 | +17.3 | [10.9, 25.0] | 0.0 | 7 / 0 / 1 | 19 / 0 |
| E only | base → it4 | plan | 4/15 | 5/15 | +6.7 | [-10.0, 42.9] | 0.3705 | 2 / 1 / 1 | 2 / 1 |
| E only | base → it4 | refusal | 34/55 | 46/55 | +21.8 | [12.2, 34.9] | 0.0 | 4 / 0 / 0 | 12 / 0 |
| F only | base → it4 | plan | 16/36 | 23/36 | +19.4 | [11.1, 27.8] | 0.004 | 3 / 0 / 1 | 7 / 0 |
| F only | base → it4 | refusal | 30/55 | 37/55 | +12.7 | [4.8, 20.0] | 0.004 | 3 / 0 / 1 | 7 / 0 |

### Per paper

| set | planner | paper | exact | refusals |
|---|---|---|---|---|
| A | base | A:2025 field review (PMC12010094) citing the method | 1/2 | 0/0 |
| A | base | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 1/1 | 1/1 |
| A | base | A:Cosma et al. 2025 PLOS ONE | 0/0 | 1/2 |
| A | base | A:Li et al. 2025 Front Microbiol | 3/7 | 0/0 |
| A | base | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | base | A:Thomas et al. 2019 Nat Med | 2/4 | 1/2 |
| A | base | A:Thompson et al. 2017 Nature (EMP) | 2/2 | 0/0 |
| A | it1 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | it1 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 1/1 | 1/1 |
| A | it1 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | it1 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | it1 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | it1 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | it1 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | it2 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | it2 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | it2 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | it2 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | it2 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | it2 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | it2 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | it3 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | it3 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | it3 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | it3 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | it3 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | it3 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | it3 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | it4 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | it4 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | it4 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | it4 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | it4 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | it4 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | it4 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | llmv0 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | llmv0 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | llmv0 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | llmv0 | A:Li et al. 2025 Front Microbiol | 5/7 | 0/0 |
| A | llmv0 | A:McDonald et al. 2018 mSystems (AGP) | 2/2 | 0/0 |
| A | llmv0 | A:Thomas et al. 2019 Nat Med | 4/4 | 2/2 |
| A | llmv0 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| A | llmv1 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | llmv1 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | llmv1 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | llmv1 | A:Li et al. 2025 Front Microbiol | 3/7 | 0/0 |
| A | llmv1 | A:McDonald et al. 2018 mSystems (AGP) | 0/2 | 0/0 |
| A | llmv1 | A:Thomas et al. 2019 Nat Med | 2/4 | 2/2 |
| A | llmv1 | A:Thompson et al. 2017 Nature (EMP) | 1/2 | 0/0 |
| B | base | B:P1 | 4/10 | 5/7 |
| B | base | B:P2 | 2/8 | 2/8 |
| B | base | B:P3 | 2/5 | 5/7 |
| B | base | B:P4 | 2/3 | 6/12 |
| B | base | B:P5 | 2/3 | 3/6 |
| B | base | B:P6 | 8/11 | 3/6 |
| B | it1 | B:P1 | 3/10 | 4/7 |
| B | it1 | B:P2 | 3/8 | 3/8 |
| B | it1 | B:P3 | 2/5 | 6/7 |
| B | it1 | B:P4 | 2/3 | 6/12 |
| B | it1 | B:P5 | 2/3 | 4/6 |
| B | it1 | B:P6 | 8/11 | 2/6 |
| B | it2 | B:P1 | 7/10 | 6/7 |
| B | it2 | B:P2 | 7/8 | 8/8 |
| B | it2 | B:P3 | 3/5 | 6/7 |
| B | it2 | B:P4 | 3/3 | 9/12 |
| B | it2 | B:P5 | 2/3 | 6/6 |
| B | it2 | B:P6 | 9/11 | 6/6 |
| B | it3 | B:P1 | 7/10 | 6/7 |
| B | it3 | B:P2 | 7/8 | 8/8 |
| B | it3 | B:P3 | 3/5 | 7/7 |
| B | it3 | B:P4 | 3/3 | 9/12 |
| B | it3 | B:P5 | 2/3 | 6/6 |
| B | it3 | B:P6 | 10/11 | 6/6 |
| B | it4 | B:P1 | 7/10 | 6/7 |
| B | it4 | B:P2 | 7/8 | 8/8 |
| B | it4 | B:P3 | 3/5 | 7/7 |
| B | it4 | B:P4 | 3/3 | 9/12 |
| B | it4 | B:P5 | 3/3 | 6/6 |
| B | it4 | B:P6 | 10/11 | 6/6 |
| B | llmv0 | B:P1 | 6/10 | 7/7 |
| B | llmv0 | B:P2 | 2/8 | 8/8 |
| B | llmv0 | B:P3 | 2/5 | 7/7 |
| B | llmv0 | B:P4 | 3/3 | 12/12 |
| B | llmv0 | B:P5 | 2/3 | 6/6 |
| B | llmv0 | B:P6 | 8/11 | 6/6 |
| B | llmv1 | B:P1 | 8/10 | 7/7 |
| B | llmv1 | B:P2 | 4/8 | 8/8 |
| B | llmv1 | B:P3 | 2/5 | 7/7 |
| B | llmv1 | B:P4 | 2/3 | 12/12 |
| B | llmv1 | B:P5 | 3/3 | 5/6 |
| B | llmv1 | B:P6 | 8/11 | 6/6 |
| C | base | C:P1 | 0/0 | 5/6 |
| C | base | C:P2 | 4/8 | 2/6 |
| C | base | C:P3 | 1/2 | 4/4 |
| C | base | C:P4 | 2/2 | 4/7 |
| C | it1 | C:P1 | 0/0 | 5/6 |
| C | it1 | C:P2 | 4/8 | 3/6 |
| C | it1 | C:P3 | 1/2 | 4/4 |
| C | it1 | C:P4 | 2/2 | 3/7 |
| C | it2 | C:P1 | 0/0 | 5/6 |
| C | it2 | C:P2 | 4/8 | 3/6 |
| C | it2 | C:P3 | 1/2 | 4/4 |
| C | it2 | C:P4 | 2/2 | 4/7 |
| C | it3 | C:P1 | 0/0 | 6/6 |
| C | it3 | C:P2 | 6/8 | 6/6 |
| C | it3 | C:P3 | 2/2 | 4/4 |
| C | it3 | C:P4 | 2/2 | 7/7 |
| C | it4 | C:P1 | 0/0 | 6/6 |
| C | it4 | C:P2 | 6/8 | 6/6 |
| C | it4 | C:P3 | 2/2 | 4/4 |
| C | it4 | C:P4 | 2/2 | 7/7 |
| C | llmv0 | C:P1 | 0/0 | 6/6 |
| C | llmv0 | C:P2 | 6/8 | 5/6 |
| C | llmv0 | C:P3 | 2/2 | 4/4 |
| C | llmv0 | C:P4 | 2/2 | 7/7 |
| C | llmv1 | C:P1 | 0/0 | 6/6 |
| C | llmv1 | C:P2 | 4/8 | 6/6 |
| C | llmv1 | C:P3 | 2/2 | 4/4 |
| C | llmv1 | C:P4 | 2/2 | 7/7 |
| D | base | D:P1 | 3/7 | 8/15 |
| D | base | D:P2 | 0/4 | 7/12 |
| D | base | D:P3 | 1/4 | 6/14 |
| D | base | D:P4 | 1/3 | 9/17 |
| D | it1 | D:P1 | 3/7 | 8/15 |
| D | it1 | D:P2 | 1/4 | 9/12 |
| D | it1 | D:P3 | 1/4 | 5/14 |
| D | it1 | D:P4 | 1/3 | 10/17 |
| D | it2 | D:P1 | 3/7 | 8/15 |
| D | it2 | D:P2 | 3/4 | 10/12 |
| D | it2 | D:P3 | 2/4 | 5/14 |
| D | it2 | D:P4 | 1/3 | 11/17 |
| D | it3 | D:P1 | 2/7 | 8/15 |
| D | it3 | D:P2 | 4/4 | 11/12 |
| D | it3 | D:P3 | 2/4 | 5/14 |
| D | it3 | D:P4 | 1/3 | 11/17 |
| D | it4 | D:P1 | 7/7 | 12/15 |
| D | it4 | D:P2 | 4/4 | 12/12 |
| D | it4 | D:P3 | 4/4 | 9/14 |
| D | it4 | D:P4 | 3/3 | 14/17 |
| D | llmv0 | D:P1 | 7/7 | 15/15 |
| D | llmv0 | D:P2 | 3/4 | 8/12 |
| D | llmv0 | D:P3 | 3/4 | 13/14 |
| D | llmv0 | D:P4 | 3/3 | 17/17 |
| D | llmv1 | D:P1 | 7/7 | 14/15 |
| D | llmv1 | D:P2 | 2/4 | 10/12 |
| D | llmv1 | D:P3 | 4/4 | 13/14 |
| D | llmv1 | D:P4 | 3/3 | 16/17 |
| E | base | E:P1 | 1/3 | 8/13 |
| E | base | E:P2 | 0/1 | 7/11 |
| E | base | E:P3 | 2/9 | 14/21 |
| E | base | E:P4 | 1/2 | 5/10 |
| E | it1 | E:P1 | 0/3 | 9/13 |
| E | it1 | E:P2 | 0/1 | 8/11 |
| E | it1 | E:P3 | 1/9 | 15/21 |
| E | it1 | E:P4 | 1/2 | 8/10 |
| E | it2 | E:P1 | 2/3 | 11/13 |
| E | it2 | E:P2 | 0/1 | 10/11 |
| E | it2 | E:P3 | 1/9 | 16/21 |
| E | it2 | E:P4 | 2/2 | 9/10 |
| E | it3 | E:P1 | 2/3 | 11/13 |
| E | it3 | E:P2 | 0/1 | 10/11 |
| E | it3 | E:P3 | 1/9 | 16/21 |
| E | it3 | E:P4 | 2/2 | 9/10 |
| E | it4 | E:P1 | 2/3 | 11/13 |
| E | it4 | E:P2 | 0/1 | 10/11 |
| E | it4 | E:P3 | 1/9 | 16/21 |
| E | it4 | E:P4 | 2/2 | 9/10 |
| E | llmv0 | E:P1 | 3/3 | 13/13 |
| E | llmv0 | E:P2 | 1/1 | 10/11 |
| E | llmv0 | E:P3 | 8/9 | 19/21 |
| E | llmv0 | E:P4 | 2/2 | 10/10 |
| E | llmv1 | E:P1 | 3/3 | 13/13 |
| E | llmv1 | E:P2 | 1/1 | 10/11 |
| E | llmv1 | E:P3 | 7/9 | 18/21 |
| E | llmv1 | E:P4 | 2/2 | 10/10 |
| F | base | F:P1 | 8/15 | 12/21 |
| F | base | F:P2 | 2/3 | 5/11 |
| F | base | F:P3 | 3/10 | 6/10 |
| F | base | F:P4 | 3/8 | 7/13 |
| F | it1 | F:P1 | 8/15 | 11/21 |
| F | it1 | F:P2 | 2/3 | 6/11 |
| F | it1 | F:P3 | 4/10 | 8/10 |
| F | it1 | F:P4 | 3/8 | 10/13 |
| F | it2 | F:P1 | 8/15 | 14/21 |
| F | it2 | F:P2 | 2/3 | 5/11 |
| F | it2 | F:P3 | 6/10 | 7/10 |
| F | it2 | F:P4 | 4/8 | 10/13 |
| F | it3 | F:P1 | 10/15 | 15/21 |
| F | it3 | F:P2 | 2/3 | 5/11 |
| F | it3 | F:P3 | 6/10 | 7/10 |
| F | it3 | F:P4 | 5/8 | 10/13 |
| F | it4 | F:P1 | 10/15 | 15/21 |
| F | it4 | F:P2 | 2/3 | 5/11 |
| F | it4 | F:P3 | 6/10 | 7/10 |
| F | it4 | F:P4 | 5/8 | 10/13 |
| F | llmv0 | F:P1 | 13/15 | 20/21 |
| F | llmv0 | F:P2 | 3/3 | 7/11 |
| F | llmv0 | F:P3 | 10/10 | 8/10 |
| F | llmv0 | F:P4 | 8/8 | 11/13 |
| F | llmv1 | F:P1 | 13/15 | 20/21 |
| F | llmv1 | F:P2 | 3/3 | 10/11 |
| F | llmv1 | F:P3 | 10/10 | 9/10 |
| F | llmv1 | F:P4 | 8/8 | 12/13 |

### Strata

| set | planner | stratum | exact | refusals |
|---|---|---|---|---|
| A | base | upstream | 0/0 | 0/0 |
| A | base | analysis-level | 11/18 | 3/5 |
| A | base | en | 9/12 | 2/4 |
| A | base | zh | 2/6 | 1/1 |
| A | base | debatable (flagged by a labelling session) | 7/13 | 0/0 |
| A | base | not flagged debatable | 4/5 | 3/5 |
| A | base | reference on an approximation module | 3/4 | 0/0 |
| A | base | reference on no approximation module (plan items) | 8/14 | 0/0 |
| A | it1 | upstream | 0/0 | 0/0 |
| A | it1 | analysis-level | 15/18 | 5/5 |
| A | it1 | en | 10/12 | 4/4 |
| A | it1 | zh | 5/6 | 1/1 |
| A | it1 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | it1 | not flagged debatable | 5/5 | 5/5 |
| A | it1 | reference on an approximation module | 4/4 | 0/0 |
| A | it1 | reference on no approximation module (plan items) | 11/14 | 0/0 |
| A | it2 | upstream | 0/0 | 0/0 |
| A | it2 | analysis-level | 14/18 | 5/5 |
| A | it2 | en | 9/12 | 4/4 |
| A | it2 | zh | 5/6 | 1/1 |
| A | it2 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | it2 | not flagged debatable | 4/5 | 5/5 |
| A | it2 | reference on an approximation module | 4/4 | 0/0 |
| A | it2 | reference on no approximation module (plan items) | 10/14 | 0/0 |
| A | it3 | upstream | 0/0 | 0/0 |
| A | it3 | analysis-level | 14/18 | 5/5 |
| A | it3 | en | 9/12 | 4/4 |
| A | it3 | zh | 5/6 | 1/1 |
| A | it3 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | it3 | not flagged debatable | 4/5 | 5/5 |
| A | it3 | reference on an approximation module | 4/4 | 0/0 |
| A | it3 | reference on no approximation module (plan items) | 10/14 | 0/0 |
| A | it4 | upstream | 0/0 | 0/0 |
| A | it4 | analysis-level | 14/18 | 5/5 |
| A | it4 | en | 9/12 | 4/4 |
| A | it4 | zh | 5/6 | 1/1 |
| A | it4 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | it4 | not flagged debatable | 4/5 | 5/5 |
| A | it4 | reference on an approximation module | 4/4 | 0/0 |
| A | it4 | reference on no approximation module (plan items) | 10/14 | 0/0 |
| A | llmv0 | upstream | 0/0 | 0/0 |
| A | llmv0 | analysis-level | 14/18 | 5/5 |
| A | llmv0 | en | 9/12 | 4/4 |
| A | llmv0 | zh | 5/6 | 1/1 |
| A | llmv0 | debatable (flagged by a labelling session) | 10/13 | 0/0 |
| A | llmv0 | not flagged debatable | 4/5 | 5/5 |
| A | llmv0 | reference on an approximation module | 4/4 | 0/0 |
| A | llmv0 | reference on no approximation module (plan items) | 10/14 | 0/0 |
| A | llmv1 | upstream | 0/0 | 0/0 |
| A | llmv1 | analysis-level | 8/18 | 5/5 |
| A | llmv1 | en | 7/12 | 4/4 |
| A | llmv1 | zh | 1/6 | 1/1 |
| A | llmv1 | debatable (flagged by a labelling session) | 4/13 | 0/0 |
| A | llmv1 | not flagged debatable | 4/5 | 5/5 |
| A | llmv1 | reference on an approximation module | 3/4 | 0/0 |
| A | llmv1 | reference on no approximation module (plan items) | 5/14 | 0/0 |
| B | base | upstream | 0/0 | 12/24 |
| B | base | analysis-level | 20/40 | 12/22 |
| B | base | en | 12/24 | 10/19 |
| B | base | zh | 8/16 | 14/27 |
| B | base | debatable (flagged by a labelling session) | 16/34 | 2/5 |
| B | base | not flagged debatable | 4/6 | 22/41 |
| B | base | reference on an approximation module | 4/10 | 0/0 |
| B | base | reference on no approximation module (plan items) | 16/30 | 0/0 |
| B | it1 | upstream | 0/0 | 16/24 |
| B | it1 | analysis-level | 20/40 | 9/22 |
| B | it1 | en | 10/24 | 13/19 |
| B | it1 | zh | 10/16 | 12/27 |
| B | it1 | debatable (flagged by a labelling session) | 17/34 | 2/5 |
| B | it1 | not flagged debatable | 3/6 | 23/41 |
| B | it1 | reference on an approximation module | 5/10 | 0/0 |
| B | it1 | reference on no approximation module (plan items) | 15/30 | 0/0 |
| B | it2 | upstream | 0/0 | 24/24 |
| B | it2 | analysis-level | 31/40 | 17/22 |
| B | it2 | en | 16/24 | 17/19 |
| B | it2 | zh | 15/16 | 24/27 |
| B | it2 | debatable (flagged by a labelling session) | 26/34 | 3/5 |
| B | it2 | not flagged debatable | 5/6 | 38/41 |
| B | it2 | reference on an approximation module | 7/10 | 0/0 |
| B | it2 | reference on no approximation module (plan items) | 24/30 | 0/0 |
| B | it3 | upstream | 0/0 | 24/24 |
| B | it3 | analysis-level | 32/40 | 18/22 |
| B | it3 | en | 17/24 | 17/19 |
| B | it3 | zh | 15/16 | 25/27 |
| B | it3 | debatable (flagged by a labelling session) | 27/34 | 4/5 |
| B | it3 | not flagged debatable | 5/6 | 38/41 |
| B | it3 | reference on an approximation module | 8/10 | 0/0 |
| B | it3 | reference on no approximation module (plan items) | 24/30 | 0/0 |
| B | it4 | upstream | 0/0 | 24/24 |
| B | it4 | analysis-level | 33/40 | 18/22 |
| B | it4 | en | 18/24 | 17/19 |
| B | it4 | zh | 15/16 | 25/27 |
| B | it4 | debatable (flagged by a labelling session) | 28/34 | 4/5 |
| B | it4 | not flagged debatable | 5/6 | 38/41 |
| B | it4 | reference on an approximation module | 8/10 | 0/0 |
| B | it4 | reference on no approximation module (plan items) | 25/30 | 0/0 |
| B | llmv0 | upstream | 0/0 | 24/24 |
| B | llmv0 | analysis-level | 23/40 | 22/22 |
| B | llmv0 | en | 11/24 | 19/19 |
| B | llmv0 | zh | 12/16 | 27/27 |
| B | llmv0 | debatable (flagged by a labelling session) | 20/34 | 5/5 |
| B | llmv0 | not flagged debatable | 3/6 | 41/41 |
| B | llmv0 | reference on an approximation module | 5/10 | 0/0 |
| B | llmv0 | reference on no approximation module (plan items) | 18/30 | 0/0 |
| B | llmv1 | upstream | 0/0 | 24/24 |
| B | llmv1 | analysis-level | 27/40 | 21/22 |
| B | llmv1 | en | 13/24 | 18/19 |
| B | llmv1 | zh | 14/16 | 27/27 |
| B | llmv1 | debatable (flagged by a labelling session) | 25/34 | 5/5 |
| B | llmv1 | not flagged debatable | 2/6 | 40/41 |
| B | llmv1 | reference on an approximation module | 6/10 | 0/0 |
| B | llmv1 | reference on no approximation module (plan items) | 21/30 | 0/0 |
| C | base | upstream | 0/0 | 12/16 |
| C | base | analysis-level | 7/12 | 3/7 |
| C | base | en | 5/7 | 8/10 |
| C | base | zh | 2/5 | 7/13 |
| C | base | debatable (flagged by a labelling session) | 3/7 | 2/3 |
| C | base | not flagged debatable | 4/5 | 13/20 |
| C | base | reference on an approximation module | 0/1 | 0/0 |
| C | base | reference on no approximation module (plan items) | 7/11 | 0/0 |
| C | it1 | upstream | 0/0 | 12/16 |
| C | it1 | analysis-level | 7/12 | 3/7 |
| C | it1 | en | 5/7 | 8/10 |
| C | it1 | zh | 2/5 | 7/13 |
| C | it1 | debatable (flagged by a labelling session) | 3/7 | 2/3 |
| C | it1 | not flagged debatable | 4/5 | 13/20 |
| C | it1 | reference on an approximation module | 0/1 | 0/0 |
| C | it1 | reference on no approximation module (plan items) | 7/11 | 0/0 |
| C | it2 | upstream | 0/0 | 13/16 |
| C | it2 | analysis-level | 7/12 | 3/7 |
| C | it2 | en | 5/7 | 8/10 |
| C | it2 | zh | 2/5 | 8/13 |
| C | it2 | debatable (flagged by a labelling session) | 3/7 | 2/3 |
| C | it2 | not flagged debatable | 4/5 | 14/20 |
| C | it2 | reference on an approximation module | 0/1 | 0/0 |
| C | it2 | reference on no approximation module (plan items) | 7/11 | 0/0 |
| C | it3 | upstream | 0/0 | 16/16 |
| C | it3 | analysis-level | 10/12 | 7/7 |
| C | it3 | en | 6/7 | 10/10 |
| C | it3 | zh | 4/5 | 13/13 |
| C | it3 | debatable (flagged by a labelling session) | 6/7 | 3/3 |
| C | it3 | not flagged debatable | 4/5 | 20/20 |
| C | it3 | reference on an approximation module | 0/1 | 0/0 |
| C | it3 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| C | it4 | upstream | 0/0 | 16/16 |
| C | it4 | analysis-level | 10/12 | 7/7 |
| C | it4 | en | 6/7 | 10/10 |
| C | it4 | zh | 4/5 | 13/13 |
| C | it4 | debatable (flagged by a labelling session) | 6/7 | 3/3 |
| C | it4 | not flagged debatable | 4/5 | 20/20 |
| C | it4 | reference on an approximation module | 0/1 | 0/0 |
| C | it4 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| C | llmv0 | upstream | 0/0 | 16/16 |
| C | llmv0 | analysis-level | 10/12 | 6/7 |
| C | llmv0 | en | 6/7 | 10/10 |
| C | llmv0 | zh | 4/5 | 12/13 |
| C | llmv0 | debatable (flagged by a labelling session) | 6/7 | 2/3 |
| C | llmv0 | not flagged debatable | 4/5 | 20/20 |
| C | llmv0 | reference on an approximation module | 0/1 | 0/0 |
| C | llmv0 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| C | llmv1 | upstream | 0/0 | 16/16 |
| C | llmv1 | analysis-level | 8/12 | 7/7 |
| C | llmv1 | en | 5/7 | 10/10 |
| C | llmv1 | zh | 3/5 | 13/13 |
| C | llmv1 | debatable (flagged by a labelling session) | 4/7 | 3/3 |
| C | llmv1 | not flagged debatable | 4/5 | 20/20 |
| C | llmv1 | reference on an approximation module | 0/1 | 0/0 |
| C | llmv1 | reference on no approximation module (plan items) | 8/11 | 0/0 |
| D | base | upstream | 0/0 | 13/19 |
| D | base | analysis-level | 5/18 | 17/39 |
| D | base | en | 2/8 | 13/30 |
| D | base | zh | 3/10 | 17/28 |
| D | base | debatable (flagged by a labelling session) | 3/12 | 3/10 |
| D | base | not flagged debatable | 2/6 | 27/48 |
| D | base | reference on an approximation module | 0/3 | 0/0 |
| D | base | reference on no approximation module (plan items) | 5/15 | 0/0 |
| D | it1 | upstream | 0/0 | 13/19 |
| D | it1 | analysis-level | 6/18 | 19/39 |
| D | it1 | en | 3/8 | 13/30 |
| D | it1 | zh | 3/10 | 19/28 |
| D | it1 | debatable (flagged by a labelling session) | 4/12 | 5/10 |
| D | it1 | not flagged debatable | 2/6 | 27/48 |
| D | it1 | reference on an approximation module | 1/3 | 0/0 |
| D | it1 | reference on no approximation module (plan items) | 5/15 | 0/0 |
| D | it2 | upstream | 0/0 | 14/19 |
| D | it2 | analysis-level | 9/18 | 20/39 |
| D | it2 | en | 6/8 | 15/30 |
| D | it2 | zh | 3/10 | 19/28 |
| D | it2 | debatable (flagged by a labelling session) | 5/12 | 6/10 |
| D | it2 | not flagged debatable | 4/6 | 28/48 |
| D | it2 | reference on an approximation module | 2/3 | 0/0 |
| D | it2 | reference on no approximation module (plan items) | 7/15 | 0/0 |
| D | it3 | upstream | 0/0 | 15/19 |
| D | it3 | analysis-level | 9/18 | 20/39 |
| D | it3 | en | 6/8 | 16/30 |
| D | it3 | zh | 3/10 | 19/28 |
| D | it3 | debatable (flagged by a labelling session) | 5/12 | 6/10 |
| D | it3 | not flagged debatable | 4/6 | 29/48 |
| D | it3 | reference on an approximation module | 3/3 | 0/0 |
| D | it3 | reference on no approximation module (plan items) | 6/15 | 0/0 |
| D | it4 | upstream | 0/0 | 19/19 |
| D | it4 | analysis-level | 18/18 | 28/39 |
| D | it4 | en | 8/8 | 24/30 |
| D | it4 | zh | 10/10 | 23/28 |
| D | it4 | debatable (flagged by a labelling session) | 12/12 | 6/10 |
| D | it4 | not flagged debatable | 6/6 | 41/48 |
| D | it4 | reference on an approximation module | 3/3 | 0/0 |
| D | it4 | reference on no approximation module (plan items) | 15/15 | 0/0 |
| D | llmv0 | upstream | 0/0 | 19/19 |
| D | llmv0 | analysis-level | 16/18 | 34/39 |
| D | llmv0 | en | 8/8 | 27/30 |
| D | llmv0 | zh | 8/10 | 26/28 |
| D | llmv0 | debatable (flagged by a labelling session) | 10/12 | 7/10 |
| D | llmv0 | not flagged debatable | 6/6 | 46/48 |
| D | llmv0 | reference on an approximation module | 2/3 | 0/0 |
| D | llmv0 | reference on no approximation module (plan items) | 14/15 | 0/0 |
| D | llmv1 | upstream | 0/0 | 19/19 |
| D | llmv1 | analysis-level | 16/18 | 34/39 |
| D | llmv1 | en | 7/8 | 27/30 |
| D | llmv1 | zh | 9/10 | 26/28 |
| D | llmv1 | debatable (flagged by a labelling session) | 10/12 | 6/10 |
| D | llmv1 | not flagged debatable | 6/6 | 47/48 |
| D | llmv1 | reference on an approximation module | 1/3 | 0/0 |
| D | llmv1 | reference on no approximation module (plan items) | 15/15 | 0/0 |
| E | base | upstream | 0/0 | 20/29 |
| E | base | analysis-level | 4/15 | 14/26 |
| E | base | en | 3/8 | 20/27 |
| E | base | zh | 1/7 | 14/28 |
| E | base | debatable (flagged by a labelling session) | 4/11 | 3/4 |
| E | base | not flagged debatable | 0/4 | 31/51 |
| E | base | reference on an approximation module | 2/4 | 0/0 |
| E | base | reference on no approximation module (plan items) | 2/11 | 0/0 |
| E | it1 | upstream | 0/0 | 22/29 |
| E | it1 | analysis-level | 2/15 | 18/26 |
| E | it1 | en | 1/8 | 22/27 |
| E | it1 | zh | 1/7 | 18/28 |
| E | it1 | debatable (flagged by a labelling session) | 2/11 | 3/4 |
| E | it1 | not flagged debatable | 0/4 | 37/51 |
| E | it1 | reference on an approximation module | 1/4 | 0/0 |
| E | it1 | reference on no approximation module (plan items) | 1/11 | 0/0 |
| E | it2 | upstream | 0/0 | 27/29 |
| E | it2 | analysis-level | 5/15 | 19/26 |
| E | it2 | en | 2/8 | 26/27 |
| E | it2 | zh | 3/7 | 20/28 |
| E | it2 | debatable (flagged by a labelling session) | 5/11 | 3/4 |
| E | it2 | not flagged debatable | 0/4 | 43/51 |
| E | it2 | reference on an approximation module | 1/4 | 0/0 |
| E | it2 | reference on no approximation module (plan items) | 4/11 | 0/0 |
| E | it3 | upstream | 0/0 | 27/29 |
| E | it3 | analysis-level | 5/15 | 19/26 |
| E | it3 | en | 2/8 | 26/27 |
| E | it3 | zh | 3/7 | 20/28 |
| E | it3 | debatable (flagged by a labelling session) | 5/11 | 3/4 |
| E | it3 | not flagged debatable | 0/4 | 43/51 |
| E | it3 | reference on an approximation module | 1/4 | 0/0 |
| E | it3 | reference on no approximation module (plan items) | 4/11 | 0/0 |
| E | it4 | upstream | 0/0 | 27/29 |
| E | it4 | analysis-level | 5/15 | 19/26 |
| E | it4 | en | 2/8 | 26/27 |
| E | it4 | zh | 3/7 | 20/28 |
| E | it4 | debatable (flagged by a labelling session) | 5/11 | 3/4 |
| E | it4 | not flagged debatable | 0/4 | 43/51 |
| E | it4 | reference on an approximation module | 1/4 | 0/0 |
| E | it4 | reference on no approximation module (plan items) | 4/11 | 0/0 |
| E | llmv0 | upstream | 0/0 | 29/29 |
| E | llmv0 | analysis-level | 14/15 | 23/26 |
| E | llmv0 | en | 8/8 | 25/27 |
| E | llmv0 | zh | 6/7 | 27/28 |
| E | llmv0 | debatable (flagged by a labelling session) | 10/11 | 2/4 |
| E | llmv0 | not flagged debatable | 4/4 | 50/51 |
| E | llmv0 | reference on an approximation module | 4/4 | 0/0 |
| E | llmv0 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| E | llmv1 | upstream | 0/0 | 29/29 |
| E | llmv1 | analysis-level | 13/15 | 22/26 |
| E | llmv1 | en | 8/8 | 24/27 |
| E | llmv1 | zh | 5/7 | 27/28 |
| E | llmv1 | debatable (flagged by a labelling session) | 9/11 | 2/4 |
| E | llmv1 | not flagged debatable | 4/4 | 49/51 |
| E | llmv1 | reference on an approximation module | 3/4 | 0/0 |
| E | llmv1 | reference on no approximation module (plan items) | 10/11 | 0/0 |
| F | base | upstream | 0/0 | 12/18 |
| F | base | analysis-level | 16/36 | 18/37 |
| F | base | en | 8/17 | 15/28 |
| F | base | zh | 8/19 | 15/27 |
| F | base | debatable (flagged by a labelling session) | 7/20 | 5/14 |
| F | base | not flagged debatable | 9/16 | 25/41 |
| F | base | reference on an approximation module | 1/2 | 0/0 |
| F | base | reference on no approximation module (plan items) | 15/34 | 0/0 |
| F | it1 | upstream | 0/0 | 13/18 |
| F | it1 | analysis-level | 17/36 | 22/37 |
| F | it1 | en | 8/17 | 15/28 |
| F | it1 | zh | 9/19 | 20/27 |
| F | it1 | debatable (flagged by a labelling session) | 7/20 | 7/14 |
| F | it1 | not flagged debatable | 10/16 | 28/41 |
| F | it1 | reference on an approximation module | 1/2 | 0/0 |
| F | it1 | reference on no approximation module (plan items) | 16/34 | 0/0 |
| F | it2 | upstream | 0/0 | 16/18 |
| F | it2 | analysis-level | 20/36 | 20/37 |
| F | it2 | en | 10/17 | 18/28 |
| F | it2 | zh | 10/19 | 18/27 |
| F | it2 | debatable (flagged by a labelling session) | 8/20 | 6/14 |
| F | it2 | not flagged debatable | 12/16 | 30/41 |
| F | it2 | reference on an approximation module | 1/2 | 0/0 |
| F | it2 | reference on no approximation module (plan items) | 19/34 | 0/0 |
| F | it3 | upstream | 0/0 | 17/18 |
| F | it3 | analysis-level | 23/36 | 20/37 |
| F | it3 | en | 12/17 | 18/28 |
| F | it3 | zh | 11/19 | 19/27 |
| F | it3 | debatable (flagged by a labelling session) | 9/20 | 6/14 |
| F | it3 | not flagged debatable | 14/16 | 31/41 |
| F | it3 | reference on an approximation module | 1/2 | 0/0 |
| F | it3 | reference on no approximation module (plan items) | 22/34 | 0/0 |
| F | it4 | upstream | 0/0 | 17/18 |
| F | it4 | analysis-level | 23/36 | 20/37 |
| F | it4 | en | 12/17 | 18/28 |
| F | it4 | zh | 11/19 | 19/27 |
| F | it4 | debatable (flagged by a labelling session) | 9/20 | 6/14 |
| F | it4 | not flagged debatable | 14/16 | 31/41 |
| F | it4 | reference on an approximation module | 1/2 | 0/0 |
| F | it4 | reference on no approximation module (plan items) | 22/34 | 0/0 |
| F | llmv0 | upstream | 0/0 | 18/18 |
| F | llmv0 | analysis-level | 34/36 | 28/37 |
| F | llmv0 | en | 16/17 | 22/28 |
| F | llmv0 | zh | 18/19 | 24/27 |
| F | llmv0 | debatable (flagged by a labelling session) | 18/20 | 6/14 |
| F | llmv0 | not flagged debatable | 16/16 | 40/41 |
| F | llmv0 | reference on an approximation module | 2/2 | 0/0 |
| F | llmv0 | reference on no approximation module (plan items) | 32/34 | 0/0 |
| F | llmv1 | upstream | 0/0 | 18/18 |
| F | llmv1 | analysis-level | 34/36 | 33/37 |
| F | llmv1 | en | 16/17 | 25/28 |
| F | llmv1 | zh | 18/19 | 26/27 |
| F | llmv1 | debatable (flagged by a labelling session) | 18/20 | 10/14 |
| F | llmv1 | not flagged debatable | 16/16 | 41/41 |
| F | llmv1 | reference on an approximation module | 2/2 | 0/0 |
| F | llmv1 | reference on no approximation module (plan items) | 32/34 | 0/0 |

## Labels: v2

### Cells (exact of plan items; refusals correct; Wilson 95%; decomposition of the plan items)

| set | planner | status | plan items | exact | Wilson | refusals | Wilson | reference inside plan | extra only | part | refused | without | macro P | macro R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | base | blind | 9 | 6 | [0.354, 0.879] | 4/11 | [0.152, 0.646] | 7 | 1 | 1 | 0 | 1 | 0.796 | 0.833 |
| A | it1 | repair source | 9 | 8 | [0.565, 0.98] | 5/11 | [0.213, 0.72] | 8 | 0 | 1 | 0 | 0 | 0.944 | 0.944 |
| A | it2 | in-distribution | 9 | 9 | [0.701, 1.0] | 5/11 | [0.213, 0.72] | 9 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| A | it3 | in-distribution | 9 | 9 | [0.701, 1.0] | 5/11 | [0.213, 0.72] | 9 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| A | it4 | in-distribution | 9 | 9 | [0.701, 1.0] | 5/11 | [0.213, 0.72] | 9 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| A | llmv0 | in-distribution | 9 | 9 | [0.701, 1.0] | 5/11 | [0.213, 0.72] | 9 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| B | base | blind | 14 | 4 | [0.117, 0.546] | 25/68 | [0.263, 0.486] | 8 | 4 | 2 | 2 | 2 | 0.512 | 0.643 |
| B | it1 | in-distribution | 14 | 5 | [0.163, 0.612] | 27/68 | [0.289, 0.516] | 9 | 4 | 1 | 3 | 1 | 0.512 | 0.679 |
| B | it2 | repair source | 14 | 10 | [0.454, 0.883] | 42/68 | [0.499, 0.724] | 11 | 1 | 2 | 1 | 0 | 0.893 | 0.857 |
| B | it3 | in-distribution | 14 | 10 | [0.454, 0.883] | 43/68 | [0.514, 0.737] | 11 | 1 | 2 | 1 | 0 | 0.893 | 0.857 |
| B | it4 | in-distribution | 14 | 11 | [0.524, 0.924] | 43/68 | [0.514, 0.737] | 12 | 1 | 2 | 0 | 0 | 0.964 | 0.929 |
| B | llmv0 | in-distribution | 14 | 10 | [0.454, 0.883] | 55/68 | [0.7, 0.885] | 10 | 0 | 0 | 4 | 0 | 0.714 | 0.714 |
| C | base | blind | 7 | 5 | [0.359, 0.918] | 17/26 | [0.462, 0.806] | 6 | 1 | 0 | 0 | 1 | 0.786 | 0.857 |
| C | it1 | blind | 7 | 5 | [0.359, 0.918] | 17/26 | [0.462, 0.806] | 6 | 1 | 0 | 0 | 1 | 0.786 | 0.857 |
| C | it2 | blind, freeze recorded with the items | 7 | 5 | [0.359, 0.918] | 18/26 | [0.5, 0.835] | 7 | 2 | 0 | 0 | 0 | 0.833 | 1.0 |
| C | it3 | repair source | 7 | 7 | [0.646, 1.0] | 25/26 | [0.811, 0.993] | 7 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| C | it4 | in-distribution | 7 | 7 | [0.646, 1.0] | 24/26 | [0.759, 0.979] | 7 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| C | llmv0 | in-distribution | 7 | 7 | [0.646, 1.0] | 24/26 | [0.759, 0.979] | 7 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| D | base | blind | 15 | 4 | [0.109, 0.52] | 30/58 | [0.392, 0.641] | 7 | 3 | 0 | 7 | 1 | 0.378 | 0.467 |
| D | it1 | blind | 15 | 4 | [0.109, 0.52] | 32/58 | [0.425, 0.673] | 7 | 3 | 0 | 6 | 2 | 0.378 | 0.467 |
| D | it2 | blind | 15 | 7 | [0.248, 0.699] | 34/58 | [0.458, 0.704] | 8 | 1 | 0 | 6 | 1 | 0.5 | 0.533 |
| D | it3 | blind, freeze recorded with the items | 15 | 6 | [0.198, 0.643] | 35/58 | [0.475, 0.719] | 7 | 1 | 1 | 6 | 1 | 0.5 | 0.5 |
| D | it4 | repair source | 15 | 14 | [0.702, 0.988] | 47/58 | [0.691, 0.891] | 14 | 0 | 1 | 0 | 0 | 1.0 | 0.967 |
| D | llmv0 | in-distribution | 15 | 14 | [0.702, 0.988] | 53/58 | [0.814, 0.963] | 14 | 0 | 0 | 1 | 0 | 0.933 | 0.933 |
| E | base | blind | 11 | 1 | [0.016, 0.377] | 34/57 | [0.467, 0.714] | 5 | 4 | 0 | 4 | 2 | 0.222 | 0.455 |
| E | it1 | blind | 11 | 1 | [0.016, 0.377] | 40/57 | [0.573, 0.805] | 5 | 4 | 0 | 4 | 2 | 0.222 | 0.455 |
| E | it2 | blind | 11 | 3 | [0.097, 0.566] | 46/57 | [0.687, 0.889] | 6 | 3 | 0 | 4 | 1 | 0.359 | 0.545 |
| E | it3 | blind | 11 | 3 | [0.097, 0.566] | 46/57 | [0.687, 0.889] | 6 | 3 | 0 | 4 | 1 | 0.359 | 0.545 |
| E | it4 | blind | 11 | 3 | [0.097, 0.566] | 46/57 | [0.687, 0.889] | 6 | 3 | 0 | 4 | 1 | 0.359 | 0.545 |
| E | llmv0 | in-distribution | 11 | 10 | [0.623, 0.984] | 51/57 | [0.789, 0.951] | 11 | 1 | 0 | 0 | 0 | 0.955 | 1.0 |
| F | base | blind | 36 | 17 | [0.32, 0.63] | 29/51 | [0.433, 0.695] | 28 | 11 | 1 | 2 | 5 | 0.622 | 0.792 |
| F | it1 | blind | 36 | 17 | [0.32, 0.63] | 34/51 | [0.53, 0.78] | 28 | 11 | 1 | 4 | 3 | 0.653 | 0.792 |
| F | it2 | blind | 36 | 20 | [0.396, 0.705] | 35/51 | [0.55, 0.797] | 28 | 8 | 1 | 5 | 2 | 0.679 | 0.792 |
| F | it3 | blind | 36 | 23 | [0.476, 0.775] | 36/51 | [0.57, 0.813] | 28 | 5 | 1 | 5 | 2 | 0.725 | 0.792 |
| F | it4 | blind | 36 | 23 | [0.476, 0.775] | 36/51 | [0.57, 0.813] | 28 | 5 | 1 | 5 | 2 | 0.736 | 0.792 |
| F | llmv0 | blind | 36 | 36 | [0.904, 1.0] | 46/51 | [0.79, 0.957] | 36 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |

### Transfer matrix (items; gained and lost)

| repair | set | status of the later version | refusals before → after | gained | lost | points | exact before → after | gained | lost | open refusal failures before | reading fixed in advance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| it1 | A | repair source | 4 → 5 of 11 | 2 | 1 | 9.1 | 6 → 8 of 9 | 2 | 0 | 7 |  |
| it1 | B | in-distribution | 25 → 27 of 68 | 6 | 4 | 2.9 | 4 → 5 of 14 | 2 | 1 | 43 |  |
| it1 | C | blind | 17 → 17 of 26 | 1 | 1 | 0.0 | 5 → 5 of 7 | 0 | 0 | 9 |  |
| it1 | D | blind | 30 → 32 of 58 | 5 | 3 | 3.4 | 4 → 4 of 15 | 0 | 0 | 28 |  |
| it1 | E | blind | 34 → 40 of 57 | 8 | 2 | 10.5 | 1 → 1 of 11 | 0 | 0 | 23 |  |
| it1 | F | blind | 29 → 34 of 51 | 9 | 4 | 9.8 | 17 → 17 of 36 | 1 | 1 | 22 |  |
| it1 | **strictly blind pool (C, D, E, F)** | blind | net +13 of 192 (gained 23, lost 10) | | | | net exact +0 of 69 | | | 82 open; 23 fixed (post hoc) | |
| it1 | **repair source A** | repair source | net +1 of 11 (9.1 points) | | | | net exact +2 of 9 | | | | |
| it2 | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 0.0 | 8 → 9 of 9 | 1 | 0 | 6 |  |
| it2 | B | repair source | 27 → 42 of 68 | 16 | 1 | 22.1 | 5 → 10 of 14 | 5 | 0 | 41 |  |
| it2 | C | blind, freeze recorded with the items | 17 → 18 of 26 | 1 | 0 | 3.8 | 5 → 5 of 7 | 0 | 0 | 9 | transferred without loss |
| it2 | D | blind | 32 → 34 of 58 | 2 | 0 | 3.4 | 4 → 7 of 15 | 3 | 0 | 26 |  |
| it2 | E | blind | 40 → 46 of 57 | 7 | 1 | 10.5 | 1 → 3 of 11 | 2 | 0 | 17 |  |
| it2 | F | blind | 34 → 35 of 51 | 4 | 3 | 2.0 | 17 → 20 of 36 | 3 | 0 | 17 |  |
| it2 | **strictly blind pool (D, E, F)** | blind | net +9 of 166 (gained 13, lost 4) | | | | net exact +8 of 62 | | | 60 open; 13 fixed (post hoc) | |
| it2 | **pool of every blind status (C, D, E, F)** | blind or qualified | net +10 of 192 (gained 14, lost 4) | | | | net exact +8 of 69 | | | 69 open; 14 fixed (post hoc) | |
| it2 | **repair source B** | repair source | net +15 of 68 (22.1 points) | | | | net exact +5 of 14 | | | | |
| it3 | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 0.0 | 9 → 9 of 9 | 0 | 0 | 6 |  |
| it3 | B | in-distribution | 42 → 43 of 68 | 1 | 0 | 1.5 | 10 → 10 of 14 | 0 | 0 | 26 |  |
| it3 | C | repair source | 18 → 25 of 26 | 7 | 0 | 26.9 | 5 → 7 of 7 | 2 | 0 | 8 |  |
| it3 | D | blind, freeze recorded with the items | 34 → 35 of 58 | 1 | 0 | 1.7 | 7 → 6 of 15 | 0 | 1 | 24 | transferred without loss |
| it3 | E | blind | 46 → 46 of 57 | 0 | 0 | 0.0 | 3 → 3 of 11 | 0 | 0 | 11 |  |
| it3 | F | blind | 35 → 36 of 51 | 1 | 0 | 2.0 | 20 → 23 of 36 | 3 | 0 | 16 |  |
| it3 | **strictly blind pool (E, F)** | blind | net +1 of 108 (gained 1, lost 0) | | | | net exact +3 of 47 | | | 27 open; 1 fixed (post hoc) | |
| it3 | **pool of every blind status (D, E, F)** | blind or qualified | net +2 of 166 (gained 2, lost 0) | | | | net exact +2 of 62 | | | 51 open; 2 fixed (post hoc) | |
| it3 | **repair source C** | repair source | net +7 of 26 (26.9 points) | | | | net exact +2 of 7 | | | | |
| it4 | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 0.0 | 9 → 9 of 9 | 0 | 0 | 6 |  |
| it4 | B | in-distribution | 43 → 43 of 68 | 0 | 0 | 0.0 | 10 → 11 of 14 | 1 | 0 | 25 |  |
| it4 | C | in-distribution | 25 → 24 of 26 | 0 | 1 | -3.8 | 7 → 7 of 7 | 0 | 0 | 1 |  |
| it4 | D | repair source | 35 → 47 of 58 | 12 | 0 | 20.7 | 6 → 14 of 15 | 8 | 0 | 23 |  |
| it4 | E | blind | 46 → 46 of 57 | 0 | 0 | 0.0 | 3 → 3 of 11 | 0 | 0 | 11 | failure to transfer |
| it4 | F | blind | 36 → 36 of 51 | 0 | 0 | 0.0 | 23 → 23 of 36 | 0 | 0 | 15 |  |
| it4 | **strictly blind pool (E, F)** | blind | net +0 of 108 (gained 0, lost 0) | | | | net exact +0 of 47 | | | 26 open; 0 fixed (post hoc) | |
| it4 | **repair source D** | repair source | net +12 of 58 (20.7 points) | | | | net exact +8 of 15 | | | | |

### Pooled readings fixed before the run

| sets | comparison | refusals before → after | exact before → after | reading | fixed in |
|---|---|---|---|---|---|
| F | base against it4 | 29 → 36 of 51 | 17 → 23 of 36 | **transferred without loss** | heldout_f_preregistration.md, reading 1 |

### Like-for-like pools (cluster bootstrap over papers in brackets)

| pool | planner | sets | papers | exact | [bootstrap] | refusals | [bootstrap] |
|---|---|---|---|---|---|---|---|
| blind to base | base | A, B, C, D, E, F | 29 | 37/92 | [0.278, 0.516] | 139/271 | [0.457, 0.562] |
| blind to it1 | it1 | C, D, E, F | 16 | 27/69 | [0.257, 0.5] | 123/192 | [0.574, 0.712] |
| blind to it2 | it2 | C, D, E, F | 16 | 35/69 | [0.373, 0.618] | 133/192 | [0.62, 0.764] |
| strictly blind to it2 | it2 | D, E, F | 12 | 30/62 | [0.333, 0.609] | 115/166 | [0.611, 0.77] |
| blind to it3 | it3 | D, E, F | 12 | 32/62 | [0.34, 0.637] | 117/166 | [0.62, 0.782] |
| strictly blind to it3 | it3 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| blind to it4 | it4 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| blind to llmv0 | llmv0 | F | 4 | 36/36 | [1.0, 1.0] | 46/51 | [0.762, 0.986] |
| blind to every rule-planner version | base | E, F | 8 | 18/47 | [0.167, 0.551] | 63/108 | [0.545, 0.619] |
| blind to every rule-planner version | it1 | E, F | 8 | 18/47 | [0.185, 0.513] | 74/108 | [0.604, 0.779] |
| blind to every rule-planner version | it2 | E, F | 8 | 23/47 | [0.294, 0.609] | 81/108 | [0.674, 0.835] |
| blind to every rule-planner version | it3 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| blind to every rule-planner version | it4 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| base vs it1, both blind | base | C, D, E, F | 16 | 27/69 | [0.245, 0.524] | 110/192 | [0.536, 0.617] |
| base vs it1, both blind | it1 | C, D, E, F | 16 | 27/69 | [0.257, 0.5] | 123/192 | [0.574, 0.712] |
| base vs it2, both blind | base | D, E, F | 12 | 22/62 | [0.191, 0.49] | 93/166 | [0.528, 0.592] |
| base vs it2, both blind | it2 | D, E, F | 12 | 30/62 | [0.333, 0.609] | 115/166 | [0.611, 0.77] |
| base vs it2, both blind or qualified | base | C, D, E, F | 16 | 27/69 | [0.245, 0.524] | 110/192 | [0.536, 0.617] |
| base vs it2, both blind or qualified | it2 | C, D, E, F | 16 | 35/69 | [0.373, 0.618] | 133/192 | [0.62, 0.764] |
| base vs it3, both blind | base | E, F | 8 | 18/47 | [0.167, 0.551] | 63/108 | [0.545, 0.619] |
| base vs it3, both blind | it3 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| base vs it3, both blind or qualified | base | D, E, F | 12 | 22/62 | [0.191, 0.49] | 93/166 | [0.528, 0.592] |
| base vs it3, both blind or qualified | it3 | D, E, F | 12 | 32/62 | [0.34, 0.637] | 117/166 | [0.62, 0.782] |
| base vs it4, both blind | base | E, F | 8 | 18/47 | [0.167, 0.551] | 63/108 | [0.545, 0.619] |
| base vs it4, both blind | it4 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| base vs llmv0, both blind | base | F | 4 | 17/36 | [0.306, 0.647] | 29/51 | [0.524, 0.622] |
| base vs llmv0, both blind | llmv0 | F | 4 | 36/36 | [1.0, 1.0] | 46/51 | [0.762, 0.986] |
| it1 vs it2, both blind | it1 | D, E, F | 12 | 22/62 | [0.204, 0.463] | 106/166 | [0.568, 0.712] |
| it1 vs it2, both blind | it2 | D, E, F | 12 | 30/62 | [0.333, 0.609] | 115/166 | [0.611, 0.77] |
| it1 vs it2, both blind or qualified | it1 | C, D, E, F | 16 | 27/69 | [0.257, 0.5] | 123/192 | [0.574, 0.712] |
| it1 vs it2, both blind or qualified | it2 | C, D, E, F | 16 | 35/69 | [0.373, 0.618] | 133/192 | [0.62, 0.764] |
| it1 vs it3, both blind | it1 | E, F | 8 | 18/47 | [0.185, 0.513] | 74/108 | [0.604, 0.779] |
| it1 vs it3, both blind | it3 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| it1 vs it3, both blind or qualified | it1 | D, E, F | 12 | 22/62 | [0.204, 0.463] | 106/166 | [0.568, 0.712] |
| it1 vs it3, both blind or qualified | it3 | D, E, F | 12 | 32/62 | [0.34, 0.637] | 117/166 | [0.62, 0.782] |
| it1 vs it4, both blind | it1 | E, F | 8 | 18/47 | [0.185, 0.513] | 74/108 | [0.604, 0.779] |
| it1 vs it4, both blind | it4 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| it1 vs llmv0, both blind | it1 | F | 4 | 17/36 | [0.368, 0.588] | 34/51 | [0.533, 0.857] |
| it1 vs llmv0, both blind | llmv0 | F | 4 | 36/36 | [1.0, 1.0] | 46/51 | [0.762, 0.986] |
| it2 vs it3, both blind | it2 | E, F | 8 | 23/47 | [0.294, 0.609] | 81/108 | [0.674, 0.835] |
| it2 vs it3, both blind | it3 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| it2 vs it3, both blind or qualified | it2 | D, E, F | 12 | 30/62 | [0.333, 0.609] | 115/166 | [0.611, 0.77] |
| it2 vs it3, both blind or qualified | it3 | D, E, F | 12 | 32/62 | [0.34, 0.637] | 117/166 | [0.62, 0.782] |
| it2 vs it4, both blind | it2 | E, F | 8 | 23/47 | [0.294, 0.609] | 81/108 | [0.674, 0.835] |
| it2 vs it4, both blind | it4 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| it2 vs llmv0, both blind | it2 | F | 4 | 20/36 | [0.519, 0.6] | 35/51 | [0.564, 0.81] |
| it2 vs llmv0, both blind | llmv0 | F | 4 | 36/36 | [1.0, 1.0] | 46/51 | [0.762, 0.986] |
| it3 vs it4, both blind | it3 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| it3 vs it4, both blind | it4 | E, F | 8 | 26/47 | [0.318, 0.694] | 82/108 | [0.688, 0.835] |
| it3 vs llmv0, both blind | it3 | F | 4 | 23/36 | [0.561, 0.706] | 36/51 | [0.58, 0.81] |
| it3 vs llmv0, both blind | llmv0 | F | 4 | 36/36 | [1.0, 1.0] | 46/51 | [0.762, 0.986] |
| it4 vs llmv0, both blind | it4 | F | 4 | 23/36 | [0.561, 0.706] | 36/51 | [0.58, 0.81] |
| it4 vs llmv0, both blind | llmv0 | F | 4 | 36/36 | [1.0, 1.0] | 46/51 | [0.762, 0.986] |
| blind to every rule-planner version, without the debatable requests | base | E, F | 8 | 9/20 | [0.143, 0.7] | 56/92 | [0.548, 0.67] |
| blind to every rule-planner version, without the debatable requests | it1 | E, F | 8 | 10/20 | [0.143, 0.8] | 65/92 | [0.617, 0.797] |
| blind to every rule-planner version, without the debatable requests | it2 | E, F | 8 | 12/20 | [0.2, 1.0] | 73/92 | [0.72, 0.867] |
| blind to every rule-planner version, without the debatable requests | it3 | E, F | 8 | 14/20 | [0.25, 1.0] | 74/92 | [0.744, 0.867] |
| blind to every rule-planner version, without the debatable requests | it4 | E, F | 8 | 14/20 | [0.25, 1.0] | 74/92 | [0.744, 0.867] |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | base | E, F | 8 | 17/43 | [0.19, 0.571] | 63/108 | [0.545, 0.619] |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | it1 | E, F | 8 | 17/43 | [0.212, 0.525] | 74/108 | [0.604, 0.779] |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | it2 | E, F | 8 | 22/43 | [0.324, 0.645] | 81/108 | [0.674, 0.835] |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | it3 | E, F | 8 | 25/43 | [0.355, 0.734] | 82/108 | [0.688, 0.835] |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | it4 | E, F | 8 | 25/43 | [0.355, 0.734] | 82/108 | [0.688, 0.835] |
| blind to every rule-planner version, without the debatable requests and without requests on an approximation module | base | E, F | 8 | 8/18 | [0.167, 0.667] | 56/92 | [0.548, 0.67] |
| blind to every rule-planner version, without the debatable requests and without requests on an approximation module | it1 | E, F | 8 | 9/18 | [0.167, 0.8] | 65/92 | [0.617, 0.797] |
| blind to every rule-planner version, without the debatable requests and without requests on an approximation module | it2 | E, F | 8 | 11/18 | [0.25, 1.0] | 73/92 | [0.72, 0.867] |
| blind to every rule-planner version, without the debatable requests and without requests on an approximation module | it3 | E, F | 8 | 13/18 | [0.286, 1.0] | 74/92 | [0.744, 0.867] |
| blind to every rule-planner version, without the debatable requests and without requests on an approximation module | it4 | E, F | 8 | 13/18 | [0.286, 1.0] | 74/92 | [0.744, 0.867] |

### Paired paper-level analysis

| pool | comparison | endpoint | before | after | difference (points) | paired bootstrap 95% (points) | share of resamples ≤ 0 | papers up / down / unchanged | items gained / lost |
|---|---|---|---|---|---|---|---|---|---|
| blind to every rule-planner version | base → it1 | plan | 18/47 | 18/47 | +0.0 | [-5.0, 5.9] | 0.6388 | 1 / 1 / 6 | 1 / 1 |
| blind to every rule-planner version | base → it1 | refusal | 63/108 | 74/108 | +10.2 | [3.3, 19.1] | 0.0018 | 7 / 1 / 0 | 12 / 1 |
| blind to every rule-planner version | base → it2 | plan | 18/47 | 23/47 | +10.6 | [-1.5, 26.3] | 0.065 | 4 / 1 / 3 | 6 / 1 |
| blind to every rule-planner version | base → it2 | refusal | 63/108 | 81/108 | +16.7 | [10.3, 25.2] | 0.0 | 7 / 0 / 1 | 18 / 0 |
| blind to every rule-planner version | base → it3 | plan | 18/47 | 26/47 | +17.0 | [7.5, 28.9] | 0.0005 | 5 / 0 / 3 | 8 / 0 |
| blind to every rule-planner version | base → it3 | refusal | 63/108 | 82/108 | +17.6 | [11.2, 25.5] | 0.0 | 7 / 0 / 1 | 19 / 0 |
| blind to every rule-planner version | base → it4 | plan | 18/47 | 26/47 | +17.0 | [7.5, 28.9] | 0.0005 | 5 / 0 / 3 | 8 / 0 |
| blind to every rule-planner version | base → it4 | refusal | 63/108 | 82/108 | +17.6 | [11.2, 25.5] | 0.0 | 7 / 0 / 1 | 19 / 0 |
| blind to every rule-planner version | it3 → it4 | plan | 26/47 | 26/47 | +0.0 | [0.0, 0.0] | 1.0 | 0 / 0 / 8 | 0 / 0 |
| blind to every rule-planner version | it3 → it4 | refusal | 82/108 | 82/108 | +0.0 | [0.0, 0.0] | 1.0 | 0 / 0 / 8 | 0 / 0 |
| blind to every rule-planner version, without the debatable requests | base → it4 | plan | 9/20 | 14/20 | +25.0 | [7.7, 42.1] | 0.01 | 3 / 0 / 2 | 5 / 0 |
| blind to every rule-planner version, without the debatable requests | base → it4 | refusal | 56/92 | 74/92 | +19.6 | [10.6, 27.8] | 0.0 | 7 / 1 / 0 | 19 / 1 |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | base → it4 | plan | 17/43 | 25/43 | +18.6 | [8.6, 31.0] | 0.0005 | 5 / 0 / 3 | 8 / 0 |
| blind to every rule-planner version, without requests whose reference rests on an approximation module | base → it4 | refusal | 63/108 | 82/108 | +17.6 | [11.2, 25.5] | 0.0 | 7 / 0 / 1 | 19 / 0 |
| E only | base → it4 | plan | 1/11 | 3/11 | +18.2 | [0.0, 50.0] | 0.0612 | 2 / 0 / 2 | 2 / 0 |
| E only | base → it4 | refusal | 34/57 | 46/57 | +21.1 | [11.7, 34.1] | 0.0 | 4 / 0 / 0 | 12 / 0 |
| F only | base → it4 | plan | 17/36 | 23/36 | +16.7 | [5.9, 26.3] | 0.004 | 3 / 0 / 1 | 6 / 0 |
| F only | base → it4 | refusal | 29/51 | 36/51 | +13.7 | [5.3, 21.4] | 0.004 | 3 / 0 / 1 | 7 / 0 |

### Per paper

| set | planner | paper | exact | refusals |
|---|---|---|---|---|
| A | base | A:2025 field review (PMC12010094) citing the method | 1/2 | 0/0 |
| A | base | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | base | A:Cosma et al. 2025 PLOS ONE | 0/0 | 1/2 |
| A | base | A:Li et al. 2025 Front Microbiol | 3/4 | 1/2 |
| A | base | A:McDonald et al. 2018 mSystems (AGP) | 0/0 | 0/1 |
| A | base | A:Thomas et al. 2019 Nat Med | 1/1 | 1/4 |
| A | base | A:Thompson et al. 2017 Nature (EMP) | 1/1 | 0/1 |
| A | it1 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | it1 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 0/1 | 1/1 |
| A | it1 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | it1 | A:Li et al. 2025 Front Microbiol | 4/4 | 0/2 |
| A | it1 | A:McDonald et al. 2018 mSystems (AGP) | 0/0 | 0/1 |
| A | it1 | A:Thomas et al. 2019 Nat Med | 1/1 | 2/4 |
| A | it1 | A:Thompson et al. 2017 Nature (EMP) | 1/1 | 0/1 |
| A | it2 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | it2 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 1/1 | 1/1 |
| A | it2 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | it2 | A:Li et al. 2025 Front Microbiol | 4/4 | 0/2 |
| A | it2 | A:McDonald et al. 2018 mSystems (AGP) | 0/0 | 0/1 |
| A | it2 | A:Thomas et al. 2019 Nat Med | 1/1 | 2/4 |
| A | it2 | A:Thompson et al. 2017 Nature (EMP) | 1/1 | 0/1 |
| A | it3 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | it3 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 1/1 | 1/1 |
| A | it3 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | it3 | A:Li et al. 2025 Front Microbiol | 4/4 | 0/2 |
| A | it3 | A:McDonald et al. 2018 mSystems (AGP) | 0/0 | 0/1 |
| A | it3 | A:Thomas et al. 2019 Nat Med | 1/1 | 2/4 |
| A | it3 | A:Thompson et al. 2017 Nature (EMP) | 1/1 | 0/1 |
| A | it4 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | it4 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 1/1 | 1/1 |
| A | it4 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | it4 | A:Li et al. 2025 Front Microbiol | 4/4 | 0/2 |
| A | it4 | A:McDonald et al. 2018 mSystems (AGP) | 0/0 | 0/1 |
| A | it4 | A:Thomas et al. 2019 Nat Med | 1/1 | 2/4 |
| A | it4 | A:Thompson et al. 2017 Nature (EMP) | 1/1 | 0/1 |
| A | llmv0 | A:2025 field review (PMC12010094) citing the method | 2/2 | 0/0 |
| A | llmv0 | A:Caporaso et al. 2011 Genome Biol (Moving Pictures) | 1/1 | 1/1 |
| A | llmv0 | A:Cosma et al. 2025 PLOS ONE | 0/0 | 2/2 |
| A | llmv0 | A:Li et al. 2025 Front Microbiol | 4/4 | 0/2 |
| A | llmv0 | A:McDonald et al. 2018 mSystems (AGP) | 0/0 | 0/1 |
| A | llmv0 | A:Thomas et al. 2019 Nat Med | 1/1 | 2/4 |
| A | llmv0 | A:Thompson et al. 2017 Nature (EMP) | 1/1 | 0/1 |
| B | base | B:P1 | 1/4 | 5/11 |
| B | base | B:P2 | 0/3 | 2/13 |
| B | base | B:P3 | 0/1 | 5/10 |
| B | base | B:P4 | 0/1 | 6/14 |
| B | base | B:P5 | 0/1 | 3/8 |
| B | base | B:P6 | 3/4 | 4/12 |
| B | it1 | B:P1 | 1/4 | 4/11 |
| B | it1 | B:P2 | 1/3 | 4/13 |
| B | it1 | B:P3 | 0/1 | 6/10 |
| B | it1 | B:P4 | 0/1 | 6/14 |
| B | it1 | B:P5 | 0/1 | 4/8 |
| B | it1 | B:P6 | 3/4 | 3/12 |
| B | it2 | B:P1 | 2/4 | 6/11 |
| B | it2 | B:P2 | 2/3 | 8/13 |
| B | it2 | B:P3 | 1/1 | 6/10 |
| B | it2 | B:P4 | 1/1 | 9/14 |
| B | it2 | B:P5 | 0/1 | 6/8 |
| B | it2 | B:P6 | 4/4 | 7/12 |
| B | it3 | B:P1 | 2/4 | 6/11 |
| B | it3 | B:P2 | 2/3 | 8/13 |
| B | it3 | B:P3 | 1/1 | 7/10 |
| B | it3 | B:P4 | 1/1 | 9/14 |
| B | it3 | B:P5 | 0/1 | 6/8 |
| B | it3 | B:P6 | 4/4 | 7/12 |
| B | it4 | B:P1 | 2/4 | 6/11 |
| B | it4 | B:P2 | 2/3 | 8/13 |
| B | it4 | B:P3 | 1/1 | 7/10 |
| B | it4 | B:P4 | 1/1 | 9/14 |
| B | it4 | B:P5 | 1/1 | 6/8 |
| B | it4 | B:P6 | 4/4 | 7/12 |
| B | llmv0 | B:P1 | 3/4 | 7/11 |
| B | llmv0 | B:P2 | 1/3 | 12/13 |
| B | llmv0 | B:P3 | 1/1 | 9/10 |
| B | llmv0 | B:P4 | 1/1 | 12/14 |
| B | llmv0 | B:P5 | 0/1 | 6/8 |
| B | llmv0 | B:P6 | 4/4 | 9/12 |
| C | base | C:P1 | 0/0 | 5/6 |
| C | base | C:P2 | 3/4 | 4/9 |
| C | base | C:P3 | 1/2 | 4/4 |
| C | base | C:P4 | 1/1 | 4/7 |
| C | it1 | C:P1 | 0/0 | 5/6 |
| C | it1 | C:P2 | 3/4 | 5/9 |
| C | it1 | C:P3 | 1/2 | 4/4 |
| C | it1 | C:P4 | 1/1 | 3/7 |
| C | it2 | C:P1 | 0/0 | 5/6 |
| C | it2 | C:P2 | 3/4 | 5/9 |
| C | it2 | C:P3 | 1/2 | 4/4 |
| C | it2 | C:P4 | 1/1 | 4/7 |
| C | it3 | C:P1 | 0/0 | 6/6 |
| C | it3 | C:P2 | 4/4 | 8/9 |
| C | it3 | C:P3 | 2/2 | 4/4 |
| C | it3 | C:P4 | 1/1 | 7/7 |
| C | it4 | C:P1 | 0/0 | 6/6 |
| C | it4 | C:P2 | 4/4 | 7/9 |
| C | it4 | C:P3 | 2/2 | 4/4 |
| C | it4 | C:P4 | 1/1 | 7/7 |
| C | llmv0 | C:P1 | 0/0 | 6/6 |
| C | llmv0 | C:P2 | 4/4 | 7/9 |
| C | llmv0 | C:P3 | 2/2 | 4/4 |
| C | llmv0 | C:P4 | 1/1 | 7/7 |
| D | base | D:P1 | 2/6 | 8/15 |
| D | base | D:P2 | 1/3 | 7/13 |
| D | base | D:P3 | 0/3 | 6/13 |
| D | base | D:P4 | 1/3 | 9/17 |
| D | it1 | D:P1 | 2/6 | 8/15 |
| D | it1 | D:P2 | 1/3 | 9/13 |
| D | it1 | D:P3 | 0/3 | 5/13 |
| D | it1 | D:P4 | 1/3 | 10/17 |
| D | it2 | D:P1 | 2/6 | 8/15 |
| D | it2 | D:P2 | 3/3 | 10/13 |
| D | it2 | D:P3 | 1/3 | 5/13 |
| D | it2 | D:P4 | 1/3 | 11/17 |
| D | it3 | D:P1 | 2/6 | 8/15 |
| D | it3 | D:P2 | 2/3 | 11/13 |
| D | it3 | D:P3 | 1/3 | 5/13 |
| D | it3 | D:P4 | 1/3 | 11/17 |
| D | it4 | D:P1 | 6/6 | 12/15 |
| D | it4 | D:P2 | 2/3 | 12/13 |
| D | it4 | D:P3 | 3/3 | 9/13 |
| D | it4 | D:P4 | 3/3 | 14/17 |
| D | llmv0 | D:P1 | 6/6 | 15/15 |
| D | llmv0 | D:P2 | 3/3 | 8/13 |
| D | llmv0 | D:P3 | 2/3 | 13/13 |
| D | llmv0 | D:P4 | 3/3 | 17/17 |
| E | base | E:P1 | 0/2 | 8/14 |
| E | base | E:P2 | 0/1 | 7/11 |
| E | base | E:P3 | 0/6 | 14/22 |
| E | base | E:P4 | 1/2 | 5/10 |
| E | it1 | E:P1 | 0/2 | 9/14 |
| E | it1 | E:P2 | 0/1 | 8/11 |
| E | it1 | E:P3 | 0/6 | 15/22 |
| E | it1 | E:P4 | 1/2 | 8/10 |
| E | it2 | E:P1 | 1/2 | 11/14 |
| E | it2 | E:P2 | 0/1 | 10/11 |
| E | it2 | E:P3 | 0/6 | 16/22 |
| E | it2 | E:P4 | 2/2 | 9/10 |
| E | it3 | E:P1 | 1/2 | 11/14 |
| E | it3 | E:P2 | 0/1 | 10/11 |
| E | it3 | E:P3 | 0/6 | 16/22 |
| E | it3 | E:P4 | 2/2 | 9/10 |
| E | it4 | E:P1 | 1/2 | 11/14 |
| E | it4 | E:P2 | 0/1 | 10/11 |
| E | it4 | E:P3 | 0/6 | 16/22 |
| E | it4 | E:P4 | 2/2 | 9/10 |
| E | llmv0 | E:P1 | 2/2 | 13/14 |
| E | llmv0 | E:P2 | 1/1 | 10/11 |
| E | llmv0 | E:P3 | 5/6 | 18/22 |
| E | llmv0 | E:P4 | 2/2 | 10/10 |
| F | base | F:P1 | 9/14 | 11/20 |
| F | base | F:P2 | 2/3 | 5/10 |
| F | base | F:P3 | 3/11 | 6/9 |
| F | base | F:P4 | 3/8 | 7/12 |
| F | it1 | F:P1 | 8/14 | 10/20 |
| F | it1 | F:P2 | 2/3 | 6/10 |
| F | it1 | F:P3 | 4/11 | 8/9 |
| F | it1 | F:P4 | 3/8 | 10/12 |
| F | it2 | F:P1 | 8/14 | 13/20 |
| F | it2 | F:P2 | 2/3 | 5/10 |
| F | it2 | F:P3 | 6/11 | 7/9 |
| F | it2 | F:P4 | 4/8 | 10/12 |
| F | it3 | F:P1 | 10/14 | 14/20 |
| F | it3 | F:P2 | 2/3 | 5/10 |
| F | it3 | F:P3 | 6/11 | 7/9 |
| F | it3 | F:P4 | 5/8 | 10/12 |
| F | it4 | F:P1 | 10/14 | 14/20 |
| F | it4 | F:P2 | 2/3 | 5/10 |
| F | it4 | F:P3 | 6/11 | 7/9 |
| F | it4 | F:P4 | 5/8 | 10/12 |
| F | llmv0 | F:P1 | 14/14 | 20/20 |
| F | llmv0 | F:P2 | 3/3 | 7/10 |
| F | llmv0 | F:P3 | 11/11 | 8/9 |
| F | llmv0 | F:P4 | 8/8 | 11/12 |

### Strata

| set | planner | stratum | exact | refusals |
|---|---|---|---|---|
| A | base | upstream | 0/0 | 0/0 |
| A | base | analysis-level | 6/9 | 4/11 |
| A | base | en | 6/8 | 3/6 |
| A | base | zh | 0/1 | 1/5 |
| A | base | debatable (flagged by a labelling session) | 3/4 | 1/6 |
| A | base | not flagged debatable | 3/5 | 3/5 |
| A | base | reference on an approximation module | 2/2 | 0/0 |
| A | base | reference on no approximation module (plan items) | 4/7 | 0/0 |
| A | it1 | upstream | 0/0 | 0/0 |
| A | it1 | analysis-level | 8/9 | 5/11 |
| A | it1 | en | 7/8 | 4/6 |
| A | it1 | zh | 1/1 | 1/5 |
| A | it1 | debatable (flagged by a labelling session) | 4/4 | 0/6 |
| A | it1 | not flagged debatable | 4/5 | 5/5 |
| A | it1 | reference on an approximation module | 2/2 | 0/0 |
| A | it1 | reference on no approximation module (plan items) | 6/7 | 0/0 |
| A | it2 | upstream | 0/0 | 0/0 |
| A | it2 | analysis-level | 9/9 | 5/11 |
| A | it2 | en | 8/8 | 4/6 |
| A | it2 | zh | 1/1 | 1/5 |
| A | it2 | debatable (flagged by a labelling session) | 4/4 | 0/6 |
| A | it2 | not flagged debatable | 5/5 | 5/5 |
| A | it2 | reference on an approximation module | 2/2 | 0/0 |
| A | it2 | reference on no approximation module (plan items) | 7/7 | 0/0 |
| A | it3 | upstream | 0/0 | 0/0 |
| A | it3 | analysis-level | 9/9 | 5/11 |
| A | it3 | en | 8/8 | 4/6 |
| A | it3 | zh | 1/1 | 1/5 |
| A | it3 | debatable (flagged by a labelling session) | 4/4 | 0/6 |
| A | it3 | not flagged debatable | 5/5 | 5/5 |
| A | it3 | reference on an approximation module | 2/2 | 0/0 |
| A | it3 | reference on no approximation module (plan items) | 7/7 | 0/0 |
| A | it4 | upstream | 0/0 | 0/0 |
| A | it4 | analysis-level | 9/9 | 5/11 |
| A | it4 | en | 8/8 | 4/6 |
| A | it4 | zh | 1/1 | 1/5 |
| A | it4 | debatable (flagged by a labelling session) | 4/4 | 0/6 |
| A | it4 | not flagged debatable | 5/5 | 5/5 |
| A | it4 | reference on an approximation module | 2/2 | 0/0 |
| A | it4 | reference on no approximation module (plan items) | 7/7 | 0/0 |
| A | llmv0 | upstream | 0/0 | 0/0 |
| A | llmv0 | analysis-level | 9/9 | 5/11 |
| A | llmv0 | en | 8/8 | 4/6 |
| A | llmv0 | zh | 1/1 | 1/5 |
| A | llmv0 | debatable (flagged by a labelling session) | 4/4 | 0/6 |
| A | llmv0 | not flagged debatable | 5/5 | 5/5 |
| A | llmv0 | reference on an approximation module | 2/2 | 0/0 |
| A | llmv0 | reference on no approximation module (plan items) | 7/7 | 0/0 |
| A | llmv1 | upstream | 0/0 | 0/0 |
| A | llmv1 | analysis-level | 0/0 | 0/0 |
| A | llmv1 | en | 0/0 | 0/0 |
| A | llmv1 | zh | 0/0 | 0/0 |
| A | llmv1 | debatable (flagged by a labelling session) | 0/0 | 0/0 |
| A | llmv1 | not flagged debatable | 0/0 | 0/0 |
| A | llmv1 | reference on an approximation module | 0/0 | 0/0 |
| A | llmv1 | reference on no approximation module (plan items) | 0/0 | 0/0 |
| B | base | upstream | 0/0 | 12/24 |
| B | base | analysis-level | 4/14 | 13/44 |
| B | base | en | 2/7 | 11/34 |
| B | base | zh | 2/7 | 14/34 |
| B | base | debatable (flagged by a labelling session) | 4/12 | 3/23 |
| B | base | not flagged debatable | 0/2 | 22/45 |
| B | base | reference on an approximation module | 0/1 | 0/0 |
| B | base | reference on no approximation module (plan items) | 4/13 | 0/0 |
| B | it1 | upstream | 0/0 | 16/24 |
| B | it1 | analysis-level | 5/14 | 11/44 |
| B | it1 | en | 1/7 | 14/34 |
| B | it1 | zh | 4/7 | 13/34 |
| B | it1 | debatable (flagged by a labelling session) | 5/12 | 4/23 |
| B | it1 | not flagged debatable | 0/2 | 23/45 |
| B | it1 | reference on an approximation module | 1/1 | 0/0 |
| B | it1 | reference on no approximation module (plan items) | 4/13 | 0/0 |
| B | it2 | upstream | 0/0 | 24/24 |
| B | it2 | analysis-level | 10/14 | 18/44 |
| B | it2 | en | 4/7 | 18/34 |
| B | it2 | zh | 6/7 | 24/34 |
| B | it2 | debatable (flagged by a labelling session) | 8/12 | 4/23 |
| B | it2 | not flagged debatable | 2/2 | 38/45 |
| B | it2 | reference on an approximation module | 1/1 | 0/0 |
| B | it2 | reference on no approximation module (plan items) | 9/13 | 0/0 |
| B | it3 | upstream | 0/0 | 24/24 |
| B | it3 | analysis-level | 10/14 | 19/44 |
| B | it3 | en | 4/7 | 18/34 |
| B | it3 | zh | 6/7 | 25/34 |
| B | it3 | debatable (flagged by a labelling session) | 8/12 | 5/23 |
| B | it3 | not flagged debatable | 2/2 | 38/45 |
| B | it3 | reference on an approximation module | 1/1 | 0/0 |
| B | it3 | reference on no approximation module (plan items) | 9/13 | 0/0 |
| B | it4 | upstream | 0/0 | 24/24 |
| B | it4 | analysis-level | 11/14 | 19/44 |
| B | it4 | en | 5/7 | 18/34 |
| B | it4 | zh | 6/7 | 25/34 |
| B | it4 | debatable (flagged by a labelling session) | 9/12 | 5/23 |
| B | it4 | not flagged debatable | 2/2 | 38/45 |
| B | it4 | reference on an approximation module | 1/1 | 0/0 |
| B | it4 | reference on no approximation module (plan items) | 10/13 | 0/0 |
| B | llmv0 | upstream | 0/0 | 24/24 |
| B | llmv0 | analysis-level | 10/14 | 31/44 |
| B | llmv0 | en | 4/7 | 26/34 |
| B | llmv0 | zh | 6/7 | 29/34 |
| B | llmv0 | debatable (flagged by a labelling session) | 8/12 | 12/23 |
| B | llmv0 | not flagged debatable | 2/2 | 43/45 |
| B | llmv0 | reference on an approximation module | 1/1 | 0/0 |
| B | llmv0 | reference on no approximation module (plan items) | 9/13 | 0/0 |
| B | llmv1 | upstream | 0/0 | 0/0 |
| B | llmv1 | analysis-level | 0/0 | 0/0 |
| B | llmv1 | en | 0/0 | 0/0 |
| B | llmv1 | zh | 0/0 | 0/0 |
| B | llmv1 | debatable (flagged by a labelling session) | 0/0 | 0/0 |
| B | llmv1 | not flagged debatable | 0/0 | 0/0 |
| B | llmv1 | reference on an approximation module | 0/0 | 0/0 |
| B | llmv1 | reference on no approximation module (plan items) | 0/0 | 0/0 |
| C | base | upstream | 0/0 | 12/16 |
| C | base | analysis-level | 5/7 | 5/10 |
| C | base | en | 5/5 | 9/11 |
| C | base | zh | 0/2 | 8/15 |
| C | base | debatable (flagged by a labelling session) | 1/3 | 3/5 |
| C | base | not flagged debatable | 4/4 | 14/21 |
| C | base | reference on an approximation module | 0/0 | 0/0 |
| C | base | reference on no approximation module (plan items) | 5/7 | 0/0 |
| C | it1 | upstream | 0/0 | 12/16 |
| C | it1 | analysis-level | 5/7 | 5/10 |
| C | it1 | en | 5/5 | 9/11 |
| C | it1 | zh | 0/2 | 8/15 |
| C | it1 | debatable (flagged by a labelling session) | 1/3 | 3/5 |
| C | it1 | not flagged debatable | 4/4 | 14/21 |
| C | it1 | reference on an approximation module | 0/0 | 0/0 |
| C | it1 | reference on no approximation module (plan items) | 5/7 | 0/0 |
| C | it2 | upstream | 0/0 | 13/16 |
| C | it2 | analysis-level | 5/7 | 5/10 |
| C | it2 | en | 5/5 | 9/11 |
| C | it2 | zh | 0/2 | 9/15 |
| C | it2 | debatable (flagged by a labelling session) | 1/3 | 3/5 |
| C | it2 | not flagged debatable | 4/4 | 15/21 |
| C | it2 | reference on an approximation module | 0/0 | 0/0 |
| C | it2 | reference on no approximation module (plan items) | 5/7 | 0/0 |
| C | it3 | upstream | 0/0 | 16/16 |
| C | it3 | analysis-level | 7/7 | 9/10 |
| C | it3 | en | 5/5 | 11/11 |
| C | it3 | zh | 2/2 | 14/15 |
| C | it3 | debatable (flagged by a labelling session) | 3/3 | 4/5 |
| C | it3 | not flagged debatable | 4/4 | 21/21 |
| C | it3 | reference on an approximation module | 0/0 | 0/0 |
| C | it3 | reference on no approximation module (plan items) | 7/7 | 0/0 |
| C | it4 | upstream | 0/0 | 16/16 |
| C | it4 | analysis-level | 7/7 | 8/10 |
| C | it4 | en | 5/5 | 11/11 |
| C | it4 | zh | 2/2 | 13/15 |
| C | it4 | debatable (flagged by a labelling session) | 3/3 | 4/5 |
| C | it4 | not flagged debatable | 4/4 | 20/21 |
| C | it4 | reference on an approximation module | 0/0 | 0/0 |
| C | it4 | reference on no approximation module (plan items) | 7/7 | 0/0 |
| C | llmv0 | upstream | 0/0 | 16/16 |
| C | llmv0 | analysis-level | 7/7 | 8/10 |
| C | llmv0 | en | 5/5 | 11/11 |
| C | llmv0 | zh | 2/2 | 13/15 |
| C | llmv0 | debatable (flagged by a labelling session) | 3/3 | 3/5 |
| C | llmv0 | not flagged debatable | 4/4 | 21/21 |
| C | llmv0 | reference on an approximation module | 0/0 | 0/0 |
| C | llmv0 | reference on no approximation module (plan items) | 7/7 | 0/0 |
| C | llmv1 | upstream | 0/0 | 0/0 |
| C | llmv1 | analysis-level | 0/0 | 0/0 |
| C | llmv1 | en | 0/0 | 0/0 |
| C | llmv1 | zh | 0/0 | 0/0 |
| C | llmv1 | debatable (flagged by a labelling session) | 0/0 | 0/0 |
| C | llmv1 | not flagged debatable | 0/0 | 0/0 |
| C | llmv1 | reference on an approximation module | 0/0 | 0/0 |
| C | llmv1 | reference on no approximation module (plan items) | 0/0 | 0/0 |
| D | base | upstream | 0/0 | 13/19 |
| D | base | analysis-level | 4/15 | 17/39 |
| D | base | en | 1/6 | 13/30 |
| D | base | zh | 3/9 | 17/28 |
| D | base | debatable (flagged by a labelling session) | 2/9 | 3/10 |
| D | base | not flagged debatable | 2/6 | 27/48 |
| D | base | reference on an approximation module | 1/2 | 0/0 |
| D | base | reference on no approximation module (plan items) | 3/13 | 0/0 |
| D | it1 | upstream | 0/0 | 13/19 |
| D | it1 | analysis-level | 4/15 | 19/39 |
| D | it1 | en | 1/6 | 13/30 |
| D | it1 | zh | 3/9 | 19/28 |
| D | it1 | debatable (flagged by a labelling session) | 2/9 | 5/10 |
| D | it1 | not flagged debatable | 2/6 | 27/48 |
| D | it1 | reference on an approximation module | 1/2 | 0/0 |
| D | it1 | reference on no approximation module (plan items) | 3/13 | 0/0 |
| D | it2 | upstream | 0/0 | 14/19 |
| D | it2 | analysis-level | 7/15 | 20/39 |
| D | it2 | en | 4/6 | 15/30 |
| D | it2 | zh | 3/9 | 19/28 |
| D | it2 | debatable (flagged by a labelling session) | 3/9 | 6/10 |
| D | it2 | not flagged debatable | 4/6 | 28/48 |
| D | it2 | reference on an approximation module | 2/2 | 0/0 |
| D | it2 | reference on no approximation module (plan items) | 5/13 | 0/0 |
| D | it3 | upstream | 0/0 | 15/19 |
| D | it3 | analysis-level | 6/15 | 20/39 |
| D | it3 | en | 4/6 | 16/30 |
| D | it3 | zh | 2/9 | 19/28 |
| D | it3 | debatable (flagged by a labelling session) | 2/9 | 6/10 |
| D | it3 | not flagged debatable | 4/6 | 29/48 |
| D | it3 | reference on an approximation module | 1/2 | 0/0 |
| D | it3 | reference on no approximation module (plan items) | 5/13 | 0/0 |
| D | it4 | upstream | 0/0 | 19/19 |
| D | it4 | analysis-level | 14/15 | 28/39 |
| D | it4 | en | 6/6 | 24/30 |
| D | it4 | zh | 8/9 | 23/28 |
| D | it4 | debatable (flagged by a labelling session) | 8/9 | 6/10 |
| D | it4 | not flagged debatable | 6/6 | 41/48 |
| D | it4 | reference on an approximation module | 1/2 | 0/0 |
| D | it4 | reference on no approximation module (plan items) | 13/13 | 0/0 |
| D | llmv0 | upstream | 0/0 | 19/19 |
| D | llmv0 | analysis-level | 14/15 | 34/39 |
| D | llmv0 | en | 6/6 | 27/30 |
| D | llmv0 | zh | 8/9 | 26/28 |
| D | llmv0 | debatable (flagged by a labelling session) | 8/9 | 7/10 |
| D | llmv0 | not flagged debatable | 6/6 | 46/48 |
| D | llmv0 | reference on an approximation module | 2/2 | 0/0 |
| D | llmv0 | reference on no approximation module (plan items) | 12/13 | 0/0 |
| D | llmv1 | upstream | 0/0 | 0/0 |
| D | llmv1 | analysis-level | 0/0 | 0/0 |
| D | llmv1 | en | 0/0 | 0/0 |
| D | llmv1 | zh | 0/0 | 0/0 |
| D | llmv1 | debatable (flagged by a labelling session) | 0/0 | 0/0 |
| D | llmv1 | not flagged debatable | 0/0 | 0/0 |
| D | llmv1 | reference on an approximation module | 0/0 | 0/0 |
| D | llmv1 | reference on no approximation module (plan items) | 0/0 | 0/0 |
| E | base | upstream | 0/0 | 20/29 |
| E | base | analysis-level | 1/11 | 14/28 |
| E | base | en | 1/6 | 20/29 |
| E | base | zh | 0/5 | 14/28 |
| E | base | debatable (flagged by a labelling session) | 1/7 | 3/6 |
| E | base | not flagged debatable | 0/4 | 31/51 |
| E | base | reference on an approximation module | 0/2 | 0/0 |
| E | base | reference on no approximation module (plan items) | 1/9 | 0/0 |
| E | it1 | upstream | 0/0 | 22/29 |
| E | it1 | analysis-level | 1/11 | 18/28 |
| E | it1 | en | 1/6 | 22/29 |
| E | it1 | zh | 0/5 | 18/28 |
| E | it1 | debatable (flagged by a labelling session) | 1/7 | 3/6 |
| E | it1 | not flagged debatable | 0/4 | 37/51 |
| E | it1 | reference on an approximation module | 0/2 | 0/0 |
| E | it1 | reference on no approximation module (plan items) | 1/9 | 0/0 |
| E | it2 | upstream | 0/0 | 27/29 |
| E | it2 | analysis-level | 3/11 | 19/28 |
| E | it2 | en | 1/6 | 26/29 |
| E | it2 | zh | 2/5 | 20/28 |
| E | it2 | debatable (flagged by a labelling session) | 3/7 | 3/6 |
| E | it2 | not flagged debatable | 0/4 | 43/51 |
| E | it2 | reference on an approximation module | 0/2 | 0/0 |
| E | it2 | reference on no approximation module (plan items) | 3/9 | 0/0 |
| E | it3 | upstream | 0/0 | 27/29 |
| E | it3 | analysis-level | 3/11 | 19/28 |
| E | it3 | en | 1/6 | 26/29 |
| E | it3 | zh | 2/5 | 20/28 |
| E | it3 | debatable (flagged by a labelling session) | 3/7 | 3/6 |
| E | it3 | not flagged debatable | 0/4 | 43/51 |
| E | it3 | reference on an approximation module | 0/2 | 0/0 |
| E | it3 | reference on no approximation module (plan items) | 3/9 | 0/0 |
| E | it4 | upstream | 0/0 | 27/29 |
| E | it4 | analysis-level | 3/11 | 19/28 |
| E | it4 | en | 1/6 | 26/29 |
| E | it4 | zh | 2/5 | 20/28 |
| E | it4 | debatable (flagged by a labelling session) | 3/7 | 3/6 |
| E | it4 | not flagged debatable | 0/4 | 43/51 |
| E | it4 | reference on an approximation module | 0/2 | 0/0 |
| E | it4 | reference on no approximation module (plan items) | 3/9 | 0/0 |
| E | llmv0 | upstream | 0/0 | 29/29 |
| E | llmv0 | analysis-level | 10/11 | 22/28 |
| E | llmv0 | en | 6/6 | 25/29 |
| E | llmv0 | zh | 4/5 | 26/28 |
| E | llmv0 | debatable (flagged by a labelling session) | 6/7 | 1/6 |
| E | llmv0 | not flagged debatable | 4/4 | 50/51 |
| E | llmv0 | reference on an approximation module | 2/2 | 0/0 |
| E | llmv0 | reference on no approximation module (plan items) | 8/9 | 0/0 |
| E | llmv1 | upstream | 0/0 | 0/0 |
| E | llmv1 | analysis-level | 0/0 | 0/0 |
| E | llmv1 | en | 0/0 | 0/0 |
| E | llmv1 | zh | 0/0 | 0/0 |
| E | llmv1 | debatable (flagged by a labelling session) | 0/0 | 0/0 |
| E | llmv1 | not flagged debatable | 0/0 | 0/0 |
| E | llmv1 | reference on an approximation module | 0/0 | 0/0 |
| E | llmv1 | reference on no approximation module (plan items) | 0/0 | 0/0 |
| F | base | upstream | 0/0 | 12/18 |
| F | base | analysis-level | 17/36 | 17/33 |
| F | base | en | 8/17 | 15/25 |
| F | base | zh | 9/19 | 14/26 |
| F | base | debatable (flagged by a labelling session) | 8/20 | 4/10 |
| F | base | not flagged debatable | 9/16 | 25/41 |
| F | base | reference on an approximation module | 1/2 | 0/0 |
| F | base | reference on no approximation module (plan items) | 16/34 | 0/0 |
| F | it1 | upstream | 0/0 | 13/18 |
| F | it1 | analysis-level | 17/36 | 21/33 |
| F | it1 | en | 7/17 | 15/25 |
| F | it1 | zh | 10/19 | 19/26 |
| F | it1 | debatable (flagged by a labelling session) | 7/20 | 6/10 |
| F | it1 | not flagged debatable | 10/16 | 28/41 |
| F | it1 | reference on an approximation module | 1/2 | 0/0 |
| F | it1 | reference on no approximation module (plan items) | 16/34 | 0/0 |
| F | it2 | upstream | 0/0 | 16/18 |
| F | it2 | analysis-level | 20/36 | 19/33 |
| F | it2 | en | 9/17 | 18/25 |
| F | it2 | zh | 11/19 | 17/26 |
| F | it2 | debatable (flagged by a labelling session) | 8/20 | 5/10 |
| F | it2 | not flagged debatable | 12/16 | 30/41 |
| F | it2 | reference on an approximation module | 1/2 | 0/0 |
| F | it2 | reference on no approximation module (plan items) | 19/34 | 0/0 |
| F | it3 | upstream | 0/0 | 17/18 |
| F | it3 | analysis-level | 23/36 | 19/33 |
| F | it3 | en | 11/17 | 18/25 |
| F | it3 | zh | 12/19 | 18/26 |
| F | it3 | debatable (flagged by a labelling session) | 9/20 | 5/10 |
| F | it3 | not flagged debatable | 14/16 | 31/41 |
| F | it3 | reference on an approximation module | 1/2 | 0/0 |
| F | it3 | reference on no approximation module (plan items) | 22/34 | 0/0 |
| F | it4 | upstream | 0/0 | 17/18 |
| F | it4 | analysis-level | 23/36 | 19/33 |
| F | it4 | en | 11/17 | 18/25 |
| F | it4 | zh | 12/19 | 18/26 |
| F | it4 | debatable (flagged by a labelling session) | 9/20 | 5/10 |
| F | it4 | not flagged debatable | 14/16 | 31/41 |
| F | it4 | reference on an approximation module | 1/2 | 0/0 |
| F | it4 | reference on no approximation module (plan items) | 22/34 | 0/0 |
| F | llmv0 | upstream | 0/0 | 18/18 |
| F | llmv0 | analysis-level | 36/36 | 28/33 |
| F | llmv0 | en | 17/17 | 22/25 |
| F | llmv0 | zh | 19/19 | 24/26 |
| F | llmv0 | debatable (flagged by a labelling session) | 20/20 | 6/10 |
| F | llmv0 | not flagged debatable | 16/16 | 40/41 |
| F | llmv0 | reference on an approximation module | 2/2 | 0/0 |
| F | llmv0 | reference on no approximation module (plan items) | 34/34 | 0/0 |
| F | llmv1 | upstream | 0/0 | 0/0 |
| F | llmv1 | analysis-level | 0/0 | 0/0 |
| F | llmv1 | en | 0/0 | 0/0 |
| F | llmv1 | zh | 0/0 | 0/0 |
| F | llmv1 | debatable (flagged by a labelling session) | 0/0 | 0/0 |
| F | llmv1 | not flagged debatable | 0/0 | 0/0 |
| F | llmv1 | reference on an approximation module | 0/0 | 0/0 |
| F | llmv1 | reference on no approximation module (plan items) | 0/0 | 0/0 |

## Run-to-run spread of the language-model planner (first run scored; repeats measure spread)

| set | prompt | runs (model per run) | exact per run | exact range | refusals correct per run | refusals range | requests where the runs differ | of which the decision (plan or refusal) differs |
|---|---|---|---|---|---|---|---|---|
| E | llmv0 | 3 (GLM-5.4, GLM-5.4, GLM-5.4) | 14, 14, 13 of 15 | 13–14 | 52, 53, 54 of 55 | 52–54 | 6 of 70 (9%) | 6 |
| F | llmv0 | 3 (GLM-5.4, GLM-5.4, GLM-5.4) | 34, 34, 34 of 36 | 34–34 | 46, 45, 50 of 55 | 45–50 | 5 of 91 (6%) | 5 |
| F | llmv1 | 3 (GLM-5.4, GLM-5.4, GLM-5.4) | 34, 33, 34 of 36 | 33–34 | 51, 51, 51 of 55 | 51–51 | 1 of 91 (1%) | 1 |