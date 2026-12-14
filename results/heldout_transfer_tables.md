# Held-out evaluation: transfer matrix, like-for-like pools, per-paper view and intervals

## Labels: first

### Cells (exact of plan items; refusals correct; Wilson 95%; decomposition of the plan items)

| set | planner | status | plan items | exact | Wilson | refusals | Wilson | reference inside plan | extra only | part | refused | without | macro P | macro R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | base | blind | 18 | 11 | [0.386, 0.797] | 3/5 | [0.231, 0.882] | 12 | 1 | 1 | 1 | 4 | 0.704 | 0.694 |
| A | it1 | repair source | 18 | 15 | [0.608, 0.942] | 5/5 | [0.566, 1.0] | 17 | 2 | 1 | 0 | 0 | 0.944 | 0.972 |
| A | it2 | in-distribution | 18 | 14 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 16 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | it3 | in-distribution | 18 | 14 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 16 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | it4 | in-distribution | 18 | 14 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 16 | 2 | 2 | 0 | 0 | 0.944 | 0.944 |
| A | llmv0 | blind | 18 | 14 | [0.548, 0.91] | 5/5 | [0.566, 1.0] | 15 | 1 | 2 | 0 | 1 | 0.917 | 0.889 |
| B | base | blind | 40 | 20 | [0.352, 0.648] | 24/46 | [0.381, 0.659] | 32 | 12 | 1 | 3 | 4 | 0.658 | 0.812 |
| B | it1 | blind | 40 | 20 | [0.352, 0.648] | 25/46 | [0.402, 0.678] | 32 | 12 | 0 | 6 | 2 | 0.633 | 0.8 |
| B | it2 | repair source | 40 | 31 | [0.625, 0.877] | 41/46 | [0.77, 0.953] | 36 | 5 | 1 | 2 | 1 | 0.863 | 0.912 |
| B | it3 | in-distribution | 40 | 32 | [0.652, 0.895] | 42/46 | [0.797, 0.966] | 36 | 4 | 1 | 2 | 1 | 0.875 | 0.912 |
| B | it4 | in-distribution | 40 | 33 | [0.681, 0.913] | 42/46 | [0.797, 0.966] | 37 | 4 | 1 | 1 | 1 | 0.9 | 0.938 |
| B | llmv0 | blind | 40 | 23 | [0.422, 0.715] | 46/46 | [0.923, 1.0] | 25 | 2 | 0 | 15 | 0 | 0.6 | 0.625 |
| C | base | blind | 12 | 7 | [0.32, 0.807] | 15/23 | [0.449, 0.812] | 8 | 1 | 0 | 2 | 2 | 0.625 | 0.667 |
| C | it1 | blind | 12 | 7 | [0.32, 0.807] | 15/23 | [0.449, 0.812] | 8 | 1 | 0 | 2 | 2 | 0.625 | 0.667 |
| C | it2 | blind, partly exposed | 12 | 7 | [0.32, 0.807] | 16/23 | [0.491, 0.844] | 9 | 2 | 0 | 2 | 1 | 0.653 | 0.75 |
| C | it3 | repair source | 12 | 10 | [0.552, 0.953] | 23/23 | [0.857, 1.0] | 10 | 0 | 0 | 2 | 0 | 0.833 | 0.833 |
| C | it4 | in-distribution | 12 | 10 | [0.552, 0.953] | 23/23 | [0.857, 1.0] | 10 | 0 | 0 | 1 | 1 | 0.833 | 0.833 |
| C | llmv0 | blind | 12 | 10 | [0.552, 0.953] | 22/23 | [0.79, 0.992] | 10 | 0 | 0 | 2 | 0 | 0.833 | 0.833 |
| D | base | blind | 18 | 5 | [0.125, 0.509] | 30/58 | [0.392, 0.641] | 9 | 4 | 1 | 7 | 1 | 0.454 | 0.528 |
| D | it1 | blind | 18 | 6 | [0.163, 0.563] | 32/58 | [0.425, 0.673] | 10 | 4 | 0 | 6 | 2 | 0.454 | 0.556 |
| D | it2 | blind | 18 | 9 | [0.29, 0.71] | 34/58 | [0.458, 0.704] | 11 | 2 | 0 | 6 | 1 | 0.556 | 0.611 |
| D | it3 | blind | 18 | 9 | [0.29, 0.71] | 35/58 | [0.475, 0.719] | 10 | 1 | 0 | 7 | 1 | 0.528 | 0.556 |
| D | it4 | repair source | 18 | 18 | [0.824, 1.0] | 47/58 | [0.691, 0.891] | 18 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| D | llmv0 | blind | 18 | 16 | [0.672, 0.969] | 53/58 | [0.814, 0.963] | 17 | 1 | 0 | 1 | 0 | 0.917 | 0.944 |
| E | base | blind | 15 | 4 | [0.109, 0.52] | 34/55 | [0.486, 0.735] | 9 | 5 | 0 | 4 | 2 | 0.38 | 0.6 |
| E | it1 | blind | 15 | 2 | [0.037, 0.379] | 40/55 | [0.598, 0.827] | 9 | 7 | 0 | 4 | 2 | 0.313 | 0.6 |
| E | it2 | blind | 15 | 5 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 10 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | it3 | blind | 15 | 5 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 10 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | it4 | blind | 15 | 5 | [0.152, 0.583] | 46/55 | [0.717, 0.911] | 10 | 5 | 0 | 4 | 1 | 0.446 | 0.667 |
| E | llmv0 | blind | 15 | 14 | [0.702, 0.988] | 52/55 | [0.851, 0.981] | 15 | 1 | 0 | 0 | 0 | 0.967 | 1.0 |

### Transfer matrix (items; gained and lost)

| iteration | set | status | refusals before → after | gained | lost | points | exact before → after | gained | lost | open refusal failures before | pre-registered reading |
|---|---|---|---|---|---|---|---|---|---|---|---|
| it1 | A | repair source | 3 → 5 of 5 | 2 | 0 | 40.0 | 11 → 15 of 18 | 5 | 1 | 2 |  |
| it1 | B | blind | 24 → 25 of 46 | 5 | 4 | 2.2 | 20 → 20 of 40 | 2 | 2 | 22 |  |
| it1 | C | blind | 15 → 15 of 23 | 1 | 1 | 0.0 | 7 → 7 of 12 | 0 | 0 | 8 |  |
| it1 | D | blind | 30 → 32 of 58 | 5 | 3 | 3.4 | 5 → 6 of 18 | 1 | 0 | 28 |  |
| it1 | E | blind | 34 → 40 of 55 | 8 | 2 | 10.9 | 4 → 2 of 15 | 0 | 2 | 21 |  |
| it1 | **blind pool (B, C, D, E)** | blind | — | +19 / −10 | | | Δ exact -1 of 85 | | | | |
| it1 | **repair source A** | in-distribution |  | Δ +2 of 5 | | 40.0 | Δ exact +4 of 18 | | | | |
| it2 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0.0 | 15 → 14 of 18 | 0 | 1 | 0 |  |
| it2 | B | repair source | 25 → 41 of 46 | 16 | 0 | 34.8 | 20 → 31 of 40 | 11 | 0 | 21 |  |
| it2 | C | blind, partly exposed | 15 → 16 of 23 | 1 | 0 | 4.3 | 7 → 7 of 12 | 0 | 0 | 8 | transferred without loss |
| it2 | D | blind | 32 → 34 of 58 | 2 | 0 | 3.4 | 6 → 9 of 18 | 3 | 0 | 26 |  |
| it2 | E | blind | 40 → 46 of 55 | 7 | 1 | 10.9 | 2 → 5 of 15 | 3 | 0 | 15 |  |
| it2 | **blind pool (C, D, E)** | blind | — | +10 / −1 | | | Δ exact +6 of 45 | | | | |
| it2 | **repair source B** | in-distribution |  | Δ +16 of 46 | | 34.8 | Δ exact +11 of 40 | | | | |
| it3 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0.0 | 14 → 14 of 18 | 0 | 0 | 0 |  |
| it3 | B | in-distribution | 41 → 42 of 46 | 1 | 0 | 2.2 | 31 → 32 of 40 | 1 | 0 | 5 |  |
| it3 | C | repair source | 16 → 23 of 23 | 7 | 0 | 30.4 | 7 → 10 of 12 | 3 | 0 | 7 |  |
| it3 | D | blind | 34 → 35 of 58 | 1 | 0 | 1.7 | 9 → 9 of 18 | 1 | 1 | 24 | transferred without loss |
| it3 | E | blind | 46 → 46 of 55 | 0 | 0 | 0.0 | 5 → 5 of 15 | 0 | 0 | 9 |  |
| it3 | **blind pool (D, E)** | blind | — | +1 / −0 | | | Δ exact +0 of 33 | | | | |
| it3 | **repair source C** | in-distribution |  | Δ +7 of 23 | | 30.4 | Δ exact +3 of 12 | | | | |
| it4 | A | in-distribution | 5 → 5 of 5 | 0 | 0 | 0.0 | 14 → 14 of 18 | 0 | 0 | 0 |  |
| it4 | B | in-distribution | 42 → 42 of 46 | 0 | 0 | 0.0 | 32 → 33 of 40 | 1 | 0 | 4 |  |
| it4 | C | in-distribution | 23 → 23 of 23 | 0 | 0 | 0.0 | 10 → 10 of 12 | 0 | 0 | 0 |  |
| it4 | D | repair source | 35 → 47 of 58 | 12 | 0 | 20.7 | 9 → 18 of 18 | 9 | 0 | 23 |  |
| it4 | E | blind | 46 → 46 of 55 | 0 | 0 | 0.0 | 5 → 5 of 15 | 0 | 0 | 9 | failure to transfer |
| it4 | **blind pool (E)** | blind | — | +0 / −0 | | | Δ exact +0 of 15 | | | | |
| it4 | **repair source D** | in-distribution |  | Δ +12 of 58 | | 20.7 | Δ exact +9 of 18 | | | | |

### Like-for-like pools (sets blind to both versions; cluster bootstrap over papers in brackets)

| pool | planner | sets | papers | exact | [bootstrap] | refusals | [bootstrap] |
|---|---|---|---|---|---|---|---|
| blind to base | base | A, B, C, D, E | 25 | 47/103 | [0.367, 0.56] | 106/187 | [0.513, 0.621] |
| blind to it1 | it1 | B, C, D, E | 18 | 35/85 | [0.301, 0.534] | 112/182 | [0.541, 0.685] |
| blind to it2 | it2 | C, D, E | 12 | 21/45 | [0.314, 0.649] | 96/136 | [0.595, 0.806] |
| blind to it3 | it3 | D, E | 8 | 14/33 | [0.234, 0.727] | 81/113 | [0.582, 0.838] |
| blind to it4 | it4 | E | 4 | 5/15 | [0.1, 0.857] | 46/55 | [0.781, 0.905] |
| blind to llmv0 | llmv0 | A, B, C, D, E | 25 | 77/103 | [0.639, 0.854] | 178/187 | [0.905, 0.989] |
| base vs it1, both blind | base | B, C, D, E | 18 | 36/85 | [0.321, 0.538] | 103/182 | [0.505, 0.624] |
| base vs it1, both blind | it1 | B, C, D, E | 18 | 35/85 | [0.301, 0.534] | 112/182 | [0.541, 0.685] |
| base vs it2, both blind | base | C, D, E | 12 | 16/45 | [0.237, 0.478] | 79/136 | [0.52, 0.646] |
| base vs it2, both blind | it2 | C, D, E | 12 | 21/45 | [0.314, 0.649] | 96/136 | [0.595, 0.806] |
| base vs it3, both blind | base | D, E | 8 | 9/33 | [0.167, 0.375] | 64/113 | [0.509, 0.619] |
| base vs it3, both blind | it3 | D, E | 8 | 14/33 | [0.234, 0.727] | 81/113 | [0.582, 0.838] |
| base vs it4, both blind | base | E | 4 | 4/15 | [0.167, 0.429] | 34/55 | [0.537, 0.658] |
| base vs it4, both blind | it4 | E | 4 | 5/15 | [0.1, 0.857] | 46/55 | [0.781, 0.905] |
| base vs llmv0, both blind | base | A, B, C, D, E | 25 | 47/103 | [0.367, 0.56] | 106/187 | [0.513, 0.621] |
| base vs llmv0, both blind | llmv0 | A, B, C, D, E | 25 | 77/103 | [0.639, 0.854] | 178/187 | [0.905, 0.989] |
| it3 vs it4, both blind | it3 | E | 4 | 5/15 | [0.1, 0.857] | 46/55 | [0.781, 0.905] |
| it3 vs it4, both blind | it4 | E | 4 | 5/15 | [0.1, 0.857] | 46/55 | [0.781, 0.905] |
| it3 vs llmv0, both blind | it3 | D, E | 8 | 14/33 | [0.234, 0.727] | 81/113 | [0.582, 0.838] |
| it3 vs llmv0, both blind | llmv0 | D, E | 8 | 30/33 | [0.833, 0.978] | 105/113 | [0.852, 0.983] |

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

### Analysis-level against upstream requests

| set | planner | stratum | exact | refusals |
|---|---|---|---|---|
| A | base | analysis-level | 11/18 | 3/5 |
| A | base | upstream | 0/0 | 0/0 |
| A | it1 | analysis-level | 15/18 | 5/5 |
| A | it1 | upstream | 0/0 | 0/0 |
| A | it2 | analysis-level | 14/18 | 5/5 |
| A | it2 | upstream | 0/0 | 0/0 |
| A | it3 | analysis-level | 14/18 | 5/5 |
| A | it3 | upstream | 0/0 | 0/0 |
| A | it4 | analysis-level | 14/18 | 5/5 |
| A | it4 | upstream | 0/0 | 0/0 |
| A | llmv0 | analysis-level | 14/18 | 5/5 |
| A | llmv0 | upstream | 0/0 | 0/0 |
| B | base | analysis-level | 20/40 | 12/22 |
| B | base | upstream | 0/0 | 12/24 |
| B | it1 | analysis-level | 20/40 | 9/22 |
| B | it1 | upstream | 0/0 | 16/24 |
| B | it2 | analysis-level | 31/40 | 17/22 |
| B | it2 | upstream | 0/0 | 24/24 |
| B | it3 | analysis-level | 32/40 | 18/22 |
| B | it3 | upstream | 0/0 | 24/24 |
| B | it4 | analysis-level | 33/40 | 18/22 |
| B | it4 | upstream | 0/0 | 24/24 |
| B | llmv0 | analysis-level | 23/40 | 22/22 |
| B | llmv0 | upstream | 0/0 | 24/24 |
| C | base | analysis-level | 7/12 | 3/7 |
| C | base | upstream | 0/0 | 12/16 |
| C | it1 | analysis-level | 7/12 | 3/7 |
| C | it1 | upstream | 0/0 | 12/16 |
| C | it2 | analysis-level | 7/12 | 3/7 |
| C | it2 | upstream | 0/0 | 13/16 |
| C | it3 | analysis-level | 10/12 | 7/7 |
| C | it3 | upstream | 0/0 | 16/16 |
| C | it4 | analysis-level | 10/12 | 7/7 |
| C | it4 | upstream | 0/0 | 16/16 |
| C | llmv0 | analysis-level | 10/12 | 6/7 |
| C | llmv0 | upstream | 0/0 | 16/16 |
| D | base | analysis-level | 5/18 | 17/39 |
| D | base | upstream | 0/0 | 13/19 |
| D | it1 | analysis-level | 6/18 | 19/39 |
| D | it1 | upstream | 0/0 | 13/19 |
| D | it2 | analysis-level | 9/18 | 20/39 |
| D | it2 | upstream | 0/0 | 14/19 |
| D | it3 | analysis-level | 9/18 | 20/39 |
| D | it3 | upstream | 0/0 | 15/19 |
| D | it4 | analysis-level | 18/18 | 28/39 |
| D | it4 | upstream | 0/0 | 19/19 |
| D | llmv0 | analysis-level | 16/18 | 34/39 |
| D | llmv0 | upstream | 0/0 | 19/19 |
| E | base | analysis-level | 4/15 | 14/26 |
| E | base | upstream | 0/0 | 20/29 |
| E | it1 | analysis-level | 2/15 | 18/26 |
| E | it1 | upstream | 0/0 | 22/29 |
| E | it2 | analysis-level | 5/15 | 19/26 |
| E | it2 | upstream | 0/0 | 27/29 |
| E | it3 | analysis-level | 5/15 | 19/26 |
| E | it3 | upstream | 0/0 | 27/29 |
| E | it4 | analysis-level | 5/15 | 19/26 |
| E | it4 | upstream | 0/0 | 27/29 |
| E | llmv0 | analysis-level | 14/15 | 23/26 |
| E | llmv0 | upstream | 0/0 | 29/29 |

## Labels: v2

### Cells (exact of plan items; refusals correct; Wilson 95%; decomposition of the plan items)

| set | planner | status | plan items | exact | Wilson | refusals | Wilson | reference inside plan | extra only | part | refused | without | macro P | macro R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | base | blind | 9 | 6 | [0.354, 0.879] | 4/11 | [0.152, 0.646] | 7 | 1 | 1 | 0 | 1 | 0.796 | 0.833 |
| A | it1 | repair source | 9 | 8 | [0.565, 0.98] | 5/11 | [0.213, 0.72] | 8 | 0 | 1 | 0 | 0 | 0.944 | 0.944 |
| A | it2 | in-distribution | 9 | 9 | [0.701, 1.0] | 5/11 | [0.213, 0.72] | 9 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| A | it3 | in-distribution | 9 | 9 | [0.701, 1.0] | 5/11 | [0.213, 0.72] | 9 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| A | it4 | in-distribution | 9 | 9 | [0.701, 1.0] | 5/11 | [0.213, 0.72] | 9 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| A | llmv0 | blind | 9 | 9 | [0.701, 1.0] | 5/11 | [0.213, 0.72] | 9 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| B | base | blind | 14 | 4 | [0.117, 0.546] | 25/68 | [0.263, 0.486] | 8 | 4 | 2 | 2 | 2 | 0.512 | 0.643 |
| B | it1 | blind | 14 | 5 | [0.163, 0.612] | 27/68 | [0.289, 0.516] | 9 | 4 | 1 | 3 | 1 | 0.512 | 0.679 |
| B | it2 | repair source | 14 | 10 | [0.454, 0.883] | 42/68 | [0.499, 0.724] | 11 | 1 | 2 | 1 | 0 | 0.893 | 0.857 |
| B | it3 | in-distribution | 14 | 10 | [0.454, 0.883] | 43/68 | [0.514, 0.737] | 11 | 1 | 2 | 1 | 0 | 0.893 | 0.857 |
| B | it4 | in-distribution | 14 | 11 | [0.524, 0.924] | 43/68 | [0.514, 0.737] | 12 | 1 | 2 | 0 | 0 | 0.964 | 0.929 |
| B | llmv0 | blind | 14 | 10 | [0.454, 0.883] | 55/68 | [0.7, 0.885] | 10 | 0 | 0 | 4 | 0 | 0.714 | 0.714 |
| C | base | blind | 7 | 5 | [0.359, 0.918] | 17/26 | [0.462, 0.806] | 6 | 1 | 0 | 0 | 1 | 0.786 | 0.857 |
| C | it1 | blind | 7 | 5 | [0.359, 0.918] | 17/26 | [0.462, 0.806] | 6 | 1 | 0 | 0 | 1 | 0.786 | 0.857 |
| C | it2 | blind, partly exposed | 7 | 5 | [0.359, 0.918] | 18/26 | [0.5, 0.835] | 7 | 2 | 0 | 0 | 0 | 0.833 | 1.0 |
| C | it3 | repair source | 7 | 7 | [0.646, 1.0] | 25/26 | [0.811, 0.993] | 7 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| C | it4 | in-distribution | 7 | 7 | [0.646, 1.0] | 24/26 | [0.759, 0.979] | 7 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| C | llmv0 | blind | 7 | 7 | [0.646, 1.0] | 24/26 | [0.759, 0.979] | 7 | 0 | 0 | 0 | 0 | 1.0 | 1.0 |
| D | base | blind | 15 | 4 | [0.109, 0.52] | 30/58 | [0.392, 0.641] | 7 | 3 | 0 | 7 | 1 | 0.378 | 0.467 |
| D | it1 | blind | 15 | 4 | [0.109, 0.52] | 32/58 | [0.425, 0.673] | 7 | 3 | 0 | 6 | 2 | 0.378 | 0.467 |
| D | it2 | blind | 15 | 7 | [0.248, 0.699] | 34/58 | [0.458, 0.704] | 8 | 1 | 0 | 6 | 1 | 0.5 | 0.533 |
| D | it3 | blind | 15 | 6 | [0.198, 0.643] | 35/58 | [0.475, 0.719] | 7 | 1 | 1 | 6 | 1 | 0.5 | 0.5 |
| D | it4 | repair source | 15 | 14 | [0.702, 0.988] | 47/58 | [0.691, 0.891] | 14 | 0 | 1 | 0 | 0 | 1.0 | 0.967 |
| D | llmv0 | blind | 15 | 14 | [0.702, 0.988] | 53/58 | [0.814, 0.963] | 14 | 0 | 0 | 1 | 0 | 0.933 | 0.933 |
| E | base | blind | 11 | 1 | [0.016, 0.377] | 34/57 | [0.467, 0.714] | 5 | 4 | 0 | 4 | 2 | 0.222 | 0.455 |
| E | it1 | blind | 11 | 1 | [0.016, 0.377] | 40/57 | [0.573, 0.805] | 5 | 4 | 0 | 4 | 2 | 0.222 | 0.455 |
| E | it2 | blind | 11 | 3 | [0.097, 0.566] | 46/57 | [0.687, 0.889] | 6 | 3 | 0 | 4 | 1 | 0.359 | 0.545 |
| E | it3 | blind | 11 | 3 | [0.097, 0.566] | 46/57 | [0.687, 0.889] | 6 | 3 | 0 | 4 | 1 | 0.359 | 0.545 |
| E | it4 | blind | 11 | 3 | [0.097, 0.566] | 46/57 | [0.687, 0.889] | 6 | 3 | 0 | 4 | 1 | 0.359 | 0.545 |
| E | llmv0 | blind | 11 | 10 | [0.623, 0.984] | 51/57 | [0.789, 0.951] | 11 | 1 | 0 | 0 | 0 | 0.955 | 1.0 |

### Transfer matrix (items; gained and lost)

| iteration | set | status | refusals before → after | gained | lost | points | exact before → after | gained | lost | open refusal failures before | pre-registered reading |
|---|---|---|---|---|---|---|---|---|---|---|---|
| it1 | A | repair source | 4 → 5 of 11 | 2 | 1 | 9.1 | 6 → 8 of 9 | 2 | 0 | 7 |  |
| it1 | B | blind | 25 → 27 of 68 | 6 | 4 | 2.9 | 4 → 5 of 14 | 2 | 1 | 43 |  |
| it1 | C | blind | 17 → 17 of 26 | 1 | 1 | 0.0 | 5 → 5 of 7 | 0 | 0 | 9 |  |
| it1 | D | blind | 30 → 32 of 58 | 5 | 3 | 3.4 | 4 → 4 of 15 | 0 | 0 | 28 |  |
| it1 | E | blind | 34 → 40 of 57 | 8 | 2 | 10.5 | 1 → 1 of 11 | 0 | 0 | 23 |  |
| it1 | **blind pool (B, C, D, E)** | blind | — | +20 / −10 | | | Δ exact +1 of 47 | | | | |
| it1 | **repair source A** | in-distribution |  | Δ +1 of 11 | | 9.1 | Δ exact +2 of 9 | | | | |
| it2 | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 0.0 | 8 → 9 of 9 | 1 | 0 | 6 |  |
| it2 | B | repair source | 27 → 42 of 68 | 16 | 1 | 22.1 | 5 → 10 of 14 | 5 | 0 | 41 |  |
| it2 | C | blind, partly exposed | 17 → 18 of 26 | 1 | 0 | 3.8 | 5 → 5 of 7 | 0 | 0 | 9 | transferred without loss |
| it2 | D | blind | 32 → 34 of 58 | 2 | 0 | 3.4 | 4 → 7 of 15 | 3 | 0 | 26 |  |
| it2 | E | blind | 40 → 46 of 57 | 7 | 1 | 10.5 | 1 → 3 of 11 | 2 | 0 | 17 |  |
| it2 | **blind pool (C, D, E)** | blind | — | +10 / −1 | | | Δ exact +5 of 33 | | | | |
| it2 | **repair source B** | in-distribution |  | Δ +15 of 68 | | 22.1 | Δ exact +5 of 14 | | | | |
| it3 | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 0.0 | 9 → 9 of 9 | 0 | 0 | 6 |  |
| it3 | B | in-distribution | 42 → 43 of 68 | 1 | 0 | 1.5 | 10 → 10 of 14 | 0 | 0 | 26 |  |
| it3 | C | repair source | 18 → 25 of 26 | 7 | 0 | 26.9 | 5 → 7 of 7 | 2 | 0 | 8 |  |
| it3 | D | blind | 34 → 35 of 58 | 1 | 0 | 1.7 | 7 → 6 of 15 | 0 | 1 | 24 | transferred without loss |
| it3 | E | blind | 46 → 46 of 57 | 0 | 0 | 0.0 | 3 → 3 of 11 | 0 | 0 | 11 |  |
| it3 | **blind pool (D, E)** | blind | — | +1 / −0 | | | Δ exact -1 of 26 | | | | |
| it3 | **repair source C** | in-distribution |  | Δ +7 of 26 | | 26.9 | Δ exact +2 of 7 | | | | |
| it4 | A | in-distribution | 5 → 5 of 11 | 0 | 0 | 0.0 | 9 → 9 of 9 | 0 | 0 | 6 |  |
| it4 | B | in-distribution | 43 → 43 of 68 | 0 | 0 | 0.0 | 10 → 11 of 14 | 1 | 0 | 25 |  |
| it4 | C | in-distribution | 25 → 24 of 26 | 0 | 1 | -3.8 | 7 → 7 of 7 | 0 | 0 | 1 |  |
| it4 | D | repair source | 35 → 47 of 58 | 12 | 0 | 20.7 | 6 → 14 of 15 | 8 | 0 | 23 |  |
| it4 | E | blind | 46 → 46 of 57 | 0 | 0 | 0.0 | 3 → 3 of 11 | 0 | 0 | 11 | failure to transfer |
| it4 | **blind pool (E)** | blind | — | +0 / −0 | | | Δ exact +0 of 11 | | | | |
| it4 | **repair source D** | in-distribution |  | Δ +12 of 58 | | 20.7 | Δ exact +8 of 15 | | | | |

### Like-for-like pools (sets blind to both versions; cluster bootstrap over papers in brackets)

| pool | planner | sets | papers | exact | [bootstrap] | refusals | [bootstrap] |
|---|---|---|---|---|---|---|---|
| blind to base | base | A, B, C, D, E | 25 | 20/56 | [0.213, 0.508] | 110/220 | [0.433, 0.56] |
| blind to it1 | it1 | B, C, D, E | 18 | 15/47 | [0.178, 0.467] | 116/209 | [0.479, 0.627] |
| blind to it2 | it2 | C, D, E | 12 | 15/33 | [0.256, 0.696] | 98/141 | [0.602, 0.784] |
| blind to it3 | it3 | D, E | 8 | 9/26 | [0.167, 0.579] | 81/115 | [0.589, 0.809] |
| blind to it4 | it4 | E | 4 | 3/11 | [0.0, 0.857] | 46/57 | [0.75, 0.905] |
| blind to llmv0 | llmv0 | A, B, C, D, E | 25 | 50/56 | [0.797, 0.967] | 188/220 | [0.788, 0.909] |
| base vs it1, both blind | base | B, C, D, E | 18 | 14/47 | [0.154, 0.449] | 106/209 | [0.438, 0.57] |
| base vs it1, both blind | it1 | B, C, D, E | 18 | 15/47 | [0.178, 0.467] | 116/209 | [0.479, 0.627] |
| base vs it2, both blind | base | C, D, E | 12 | 10/33 | [0.143, 0.5] | 81/141 | [0.527, 0.631] |
| base vs it2, both blind | it2 | C, D, E | 12 | 15/33 | [0.256, 0.696] | 98/141 | [0.602, 0.784] |
| base vs it3, both blind | base | D, E | 8 | 5/26 | [0.056, 0.323] | 64/115 | [0.514, 0.597] |
| base vs it3, both blind | it3 | D, E | 8 | 9/26 | [0.167, 0.579] | 81/115 | [0.589, 0.809] |
| base vs it4, both blind | base | E | 4 | 1/11 | [0.0, 0.375] | 34/57 | [0.537, 0.636] |
| base vs it4, both blind | it4 | E | 4 | 3/11 | [0.0, 0.857] | 46/57 | [0.75, 0.905] |
| base vs llmv0, both blind | base | A, B, C, D, E | 25 | 20/56 | [0.213, 0.508] | 110/220 | [0.433, 0.56] |
| base vs llmv0, both blind | llmv0 | A, B, C, D, E | 25 | 50/56 | [0.797, 0.967] | 188/220 | [0.788, 0.909] |
| it3 vs it4, both blind | it3 | E | 4 | 3/11 | [0.0, 0.857] | 46/57 | [0.75, 0.905] |
| it3 vs it4, both blind | it4 | E | 4 | 3/11 | [0.0, 0.857] | 46/57 | [0.75, 0.905] |
| it3 vs llmv0, both blind | it3 | D, E | 8 | 9/26 | [0.167, 0.579] | 81/115 | [0.589, 0.809] |
| it3 vs llmv0, both blind | llmv0 | D, E | 8 | 24/26 | [0.833, 1.0] | 104/115 | [0.81, 0.982] |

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

### Analysis-level against upstream requests

| set | planner | stratum | exact | refusals |
|---|---|---|---|---|
| A | base | analysis-level | 6/9 | 4/11 |
| A | base | upstream | 0/0 | 0/0 |
| A | it1 | analysis-level | 8/9 | 5/11 |
| A | it1 | upstream | 0/0 | 0/0 |
| A | it2 | analysis-level | 9/9 | 5/11 |
| A | it2 | upstream | 0/0 | 0/0 |
| A | it3 | analysis-level | 9/9 | 5/11 |
| A | it3 | upstream | 0/0 | 0/0 |
| A | it4 | analysis-level | 9/9 | 5/11 |
| A | it4 | upstream | 0/0 | 0/0 |
| A | llmv0 | analysis-level | 9/9 | 5/11 |
| A | llmv0 | upstream | 0/0 | 0/0 |
| B | base | analysis-level | 4/14 | 13/44 |
| B | base | upstream | 0/0 | 12/24 |
| B | it1 | analysis-level | 5/14 | 11/44 |
| B | it1 | upstream | 0/0 | 16/24 |
| B | it2 | analysis-level | 10/14 | 18/44 |
| B | it2 | upstream | 0/0 | 24/24 |
| B | it3 | analysis-level | 10/14 | 19/44 |
| B | it3 | upstream | 0/0 | 24/24 |
| B | it4 | analysis-level | 11/14 | 19/44 |
| B | it4 | upstream | 0/0 | 24/24 |
| B | llmv0 | analysis-level | 10/14 | 31/44 |
| B | llmv0 | upstream | 0/0 | 24/24 |
| C | base | analysis-level | 5/7 | 5/10 |
| C | base | upstream | 0/0 | 12/16 |
| C | it1 | analysis-level | 5/7 | 5/10 |
| C | it1 | upstream | 0/0 | 12/16 |
| C | it2 | analysis-level | 5/7 | 5/10 |
| C | it2 | upstream | 0/0 | 13/16 |
| C | it3 | analysis-level | 7/7 | 9/10 |
| C | it3 | upstream | 0/0 | 16/16 |
| C | it4 | analysis-level | 7/7 | 8/10 |
| C | it4 | upstream | 0/0 | 16/16 |
| C | llmv0 | analysis-level | 7/7 | 8/10 |
| C | llmv0 | upstream | 0/0 | 16/16 |
| D | base | analysis-level | 4/15 | 17/39 |
| D | base | upstream | 0/0 | 13/19 |
| D | it1 | analysis-level | 4/15 | 19/39 |
| D | it1 | upstream | 0/0 | 13/19 |
| D | it2 | analysis-level | 7/15 | 20/39 |
| D | it2 | upstream | 0/0 | 14/19 |
| D | it3 | analysis-level | 6/15 | 20/39 |
| D | it3 | upstream | 0/0 | 15/19 |
| D | it4 | analysis-level | 14/15 | 28/39 |
| D | it4 | upstream | 0/0 | 19/19 |
| D | llmv0 | analysis-level | 14/15 | 34/39 |
| D | llmv0 | upstream | 0/0 | 19/19 |
| E | base | analysis-level | 1/11 | 14/28 |
| E | base | upstream | 0/0 | 20/29 |
| E | it1 | analysis-level | 1/11 | 18/28 |
| E | it1 | upstream | 0/0 | 22/29 |
| E | it2 | analysis-level | 3/11 | 19/28 |
| E | it2 | upstream | 0/0 | 27/29 |
| E | it3 | analysis-level | 3/11 | 19/28 |
| E | it3 | upstream | 0/0 | 27/29 |
| E | it4 | analysis-level | 3/11 | 19/28 |
| E | it4 | upstream | 0/0 | 27/29 |
| E | llmv0 | analysis-level | 10/11 | 22/28 |
| E | llmv0 | upstream | 0/0 | 29/29 |
