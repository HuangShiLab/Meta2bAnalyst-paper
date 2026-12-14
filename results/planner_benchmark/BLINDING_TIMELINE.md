# Blinding timeline, derived from the commit histories

Written by `scripts/heldout_timeline.py` from the git logs of the paper repository and the software repository (local time, UTC+8). A version is *frozen* at the earliest time its exact `planner.py` content is evidenced: the first software commit holding that file content, or the first paper-repository commit whose message records its hash, whichever is earlier.

## Planner versions

| version | planner.py sha256 (prefix) | content first in the software repository | hash first recorded in the paper repository | frozen at | software commit | registry = shipped |
|---|---|---|---|---|---|---|
| base | 30454f79 | 2026-12-04 10:22:44 (73d5fd4) | 2026-12-14 09:17:45 (328ba8e) | **2026-12-04 10:22:44** | 5d5039b 2026-12-14 09:17:33 | yes |
| it1 | dabd9295 | 2026-12-14 10:45:14 (e94dc99) | 2026-12-14 10:02:02 (7903c73) | **2026-12-14 10:02:02** | e94dc99 2026-12-14 10:45:14 | yes |
| it2 | 879badb7 | 2026-12-14 10:56:16 (313875b) | 2026-12-14 10:46:36 (20771a9) | **2026-12-14 10:46:36** | 313875b 2026-12-14 10:56:16 | yes |
| it3 | dc776d57 | 2026-12-14 11:18:54 (4cc130d) | 2026-12-14 11:12:06 (ff15395) | **2026-12-14 11:12:06** | 4cc130d 2026-12-14 11:18:54 | yes |
| it4 | 60646d33 | 2026-12-14 12:13:42 (d9a2199) | 2026-12-14 11:39:38 (a1e7dac) | **2026-12-14 11:39:38** | d9a2199 2026-12-14 12:13:42 | yes |

## Request sets

| set | authoring brief committed | items committed | pre-registration committed | a run of any version first committed |
|---|---|---|---|---|
| A | – | 2026-12-13 23:52:32 (0bb14be) | – | 2026-12-13 23:52:32 (0bb14be) |
| B | – | 2026-12-14 09:52:02 (9b620e7) | – | 2026-12-14 09:56:13 (ce00f57) |
| C | – | 2026-12-14 10:46:36 (20771a9) | 2026-12-14 10:46:36 (20771a9) | 2026-12-14 10:54:51 (399350d) |
| D | – | 2026-12-14 11:12:06 (ff15395) | 2026-12-14 11:15:22 (98a7dbf) | 2026-12-14 11:18:56 (4a84f8e) |
| E | – | 2026-12-14 11:52:30 (ad5e5b3) | 2026-12-14 11:52:30 (ad5e5b3) | 2026-12-14 12:04:10 (1232e25) |
| F | 2026-12-14 13:51:37 (491d65a) | 2026-12-14 14:59:18 (c8d5f0d) | 2026-12-14 14:59:18 (c8d5f0d) | 2026-12-14 15:13:07 (9c46235) |

## Check of every cell's status against these times

A *blind* cell requires the version to be frozen no later than the commit of the set's items and no later than the first commit of a run of that version on the set. The two qualified statuses require the second condition only.

| set | version | file tag | status | version frozen | items committed | this version's run first committed | check |
|---|---|---|---|---|---|---|---|
| A | base | prefix | blind | 2026-12-04 10:22:44 | 2026-12-13 23:52:32 | 2026-12-13 23:52:32 | passes |
| A | it1 | postfix | repair source | 2026-12-14 10:02:02 | 2026-12-13 23:52:32 | 2026-12-14 10:02:02 | not applicable |
| A | it2 | post2 | in-distribution | 2026-12-14 10:46:36 | 2026-12-13 23:52:32 | 2026-12-14 10:54:51 | not applicable |
| A | it3 | post3 | in-distribution | 2026-12-14 11:12:06 | 2026-12-13 23:52:32 | 2026-12-14 11:12:06 | not applicable |
| A | it4 | post4 | in-distribution | 2026-12-14 11:39:38 | 2026-12-13 23:52:32 | 2026-12-14 11:39:38 | not applicable |
| B | base | prefix | blind | 2026-12-04 10:22:44 | 2026-12-14 09:52:02 | 2026-12-14 09:56:13 | passes |
| B | it1 | postfix | blind, freeze recorded with the run | 2026-12-14 10:02:02 | 2026-12-14 09:52:02 | 2026-12-14 10:02:02 | passes |
| B | it2 | post2 | repair source | 2026-12-14 10:46:36 | 2026-12-14 09:52:02 | 2026-12-14 10:54:51 | not applicable |
| B | it3 | post3 | in-distribution | 2026-12-14 11:12:06 | 2026-12-14 09:52:02 | 2026-12-14 11:12:06 | not applicable |
| B | it4 | post4 | in-distribution | 2026-12-14 11:39:38 | 2026-12-14 09:52:02 | 2026-12-14 11:39:38 | not applicable |
| C | base | base | blind | 2026-12-04 10:22:44 | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | it1 | prefix | blind | 2026-12-14 10:02:02 | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | it2 | postfix | blind, partly exposed | 2026-12-14 10:46:36 | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | it3 | post3 | repair source | 2026-12-14 11:12:06 | 2026-12-14 10:46:36 | 2026-12-14 11:12:06 | not applicable |
| C | it4 | post4 | in-distribution | 2026-12-14 11:39:38 | 2026-12-14 10:46:36 | 2026-12-14 11:39:38 | not applicable |
| D | base | base | blind | 2026-12-04 10:22:44 | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | it1 | it1 | blind | 2026-12-14 10:02:02 | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | it2 | it2 | blind | 2026-12-14 10:46:36 | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | it3 | it3 | blind | 2026-12-14 11:12:06 | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | it4 | post4 | repair source | 2026-12-14 11:39:38 | 2026-12-14 11:12:06 | 2026-12-14 11:39:38 | not applicable |
| E | base | base | blind | 2026-12-04 10:22:44 | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | it1 | it1 | blind | 2026-12-14 10:02:02 | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | it2 | it2 | blind | 2026-12-14 10:46:36 | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | it3 | it3 | blind | 2026-12-14 11:12:06 | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | it4 | it4 | blind | 2026-12-14 11:39:38 | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| F | base | base | blind | 2026-12-04 10:22:44 | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | it1 | it1 | blind | 2026-12-14 10:02:02 | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | it2 | it2 | blind | 2026-12-14 10:46:36 | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | it3 | it3 | blind | 2026-12-14 11:12:06 | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | it4 | it4 | blind | 2026-12-14 11:39:38 | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |

20 of 20 cells with a blinding status pass; the module registry is identical in all five versions: yes.
