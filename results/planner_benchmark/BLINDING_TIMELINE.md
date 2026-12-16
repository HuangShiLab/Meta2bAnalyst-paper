# Blinding timeline, derived from the commit histories

Written by `scripts/heldout_timeline.py` from the git logs of the paper repository and the software repository (local time, UTC+8). A rule-planner version is *frozen* at the earliest time its exact `planner.py` content is evidenced: the first software commit holding that file content, or the first paper-repository commit whose message records its hash, whichever is earlier. A language-model prompt version is frozen at the first commit that holds the prompt file.

## Planner versions

| version | kind | sha256 (prefix) | frozen at | evidenced by | hash first recorded in the paper repository | content first in the software repository | software commit | minutes from freeze to software commit | registry = shipped |
|---|---|---|---|---|---|---|---|---|---|
| base | rule planner | 30454f79 | **2026-12-04 10:22:44** | software (73d5fd4) | 2026-12-14 09:17:45 (328ba8e) | 2026-12-04 10:22:44 (73d5fd4) | 5d5039b 2026-12-14 09:17:33 | 238.9 | yes |
| it1 | rule planner | dabd9295 | **2026-12-14 10:02:02** | paper (hash in a commit message) (7903c73) | 2026-12-14 10:02:02 (7903c73) | 2026-12-14 10:45:14 (e94dc99) | e94dc99 2026-12-14 10:45:14 | 0.7 | yes |
| it2 | rule planner | 879badb7 | **2026-12-14 10:46:36** | paper (hash in a commit message) (20771a9) | 2026-12-14 10:46:36 (20771a9) | 2026-12-14 10:56:16 (313875b) | 313875b 2026-12-14 10:56:16 | 0.2 | yes |
| it3 | rule planner | dc776d57 | **2026-12-14 11:12:06** | paper (hash in a commit message) (ff15395) | 2026-12-14 11:12:06 (ff15395) | 2026-12-14 11:18:54 (4cc130d) | 4cc130d 2026-12-14 11:18:54 | 0.1 | yes |
| it4 | rule planner | 60646d33 | **2026-12-14 11:39:38** | paper (hash in a commit message) (a1e7dac) | 2026-12-14 11:39:38 (a1e7dac) | 2026-12-14 12:13:42 (d9a2199) | d9a2199 2026-12-14 12:13:42 | 0.6 | yes |
| llmv0 | language-model prompt | a15c1706 | **2026-12-14 13:12:39** | paper repository (14d8b8e) | – | – | – | – | – |
| llmv1 | language-model prompt | 2b29fe22 | **2026-12-14 16:59:53** | paper repository (3b6994f) | – | – | – | – | – |

## Request sets

| set | authoring brief committed | items committed | pre-registration committed | a run of any version first committed |
|---|---|---|---|---|
| A | – | 2026-12-13 23:52:32 (0bb14be) | – | 2026-12-13 23:52:32 (0bb14be) |
| B | – | 2026-12-14 09:52:02 (9b620e7) | – | 2026-12-14 09:56:13 (ce00f57) |
| C | – | 2026-12-14 10:46:36 (20771a9) | 2026-12-14 10:46:36 (20771a9) | 2026-12-14 10:54:51 (399350d) |
| D | – | 2026-12-14 11:12:06 (ff15395) | 2026-12-14 11:15:22 (98a7dbf) | 2026-12-14 11:18:56 (4a84f8e) |
| E | – | 2026-12-14 11:52:30 (ad5e5b3) | 2026-12-14 11:52:30 (ad5e5b3) | 2026-12-14 12:04:10 (1232e25) |
| F | 2026-12-14 13:51:37 (491d65a) | 2026-12-14 14:59:18 (c8d5f0d) | 2026-12-14 14:59:18 (c8d5f0d) | 2026-12-14 15:13:07 (9c46235) |
| G | 2026-12-14 16:32:22 (095e1b9) | 2026-12-16 11:22:48 (7996634) | 2026-12-16 11:23:16 (d080ba8) | 2026-12-16 11:24:25 (b13f9d5) |
| H | 2026-12-14 16:32:22 (095e1b9) | 2026-12-16 11:32:45 (60d20be) | 2026-12-16 11:23:16 (d080ba8) | 2026-12-16 11:33:58 (e9b0a60) |

## Status of every set x version cell, derived by the rule in the script's docstring

| set | version | file tag | status | partly exposed | version frozen | evidenced in | items committed | this version's run first committed | check |
|---|---|---|---|---|---|---|---|---|---|
| A | base | prefix | blind | no | 2026-12-04 10:22:44 | software | 2026-12-13 23:52:32 | 2026-12-13 23:52:32 | passes |
| A | it1 | postfix | repair source | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 10:02:02 | passes |
| A | it2 | post2 | in-distribution | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 10:54:51 | passes |
| A | it3 | post3 | in-distribution | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 11:12:06 | passes |
| A | it4 | post4 | in-distribution | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-13 23:52:32 | 2026-12-14 11:39:38 | passes |
| A | llmv0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-13 23:52:32 | 2026-12-14 13:42:05 | passes |
| A | llmv1 | llmv1 | in-distribution | no | 2026-12-14 16:59:53 | paper | 2026-12-13 23:52:32 | 2026-12-16 11:09:27 | passes |
| B | base | prefix | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 09:52:02 | 2026-12-14 09:56:13 | passes |
| B | it1 | postfix | in-distribution | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 10:02:02 | passes |
| B | it2 | post2 | repair source | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 10:54:51 | passes |
| B | it3 | post3 | in-distribution | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 11:12:06 | passes |
| B | it4 | post4 | in-distribution | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 09:52:02 | 2026-12-14 11:39:38 | passes |
| B | llmv0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 09:52:02 | 2026-12-14 13:52:44 | passes |
| B | llmv1 | llmv1 | in-distribution | no | 2026-12-14 16:59:53 | paper | 2026-12-14 09:52:02 | 2026-12-16 11:09:27 | passes |
| C | base | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | it1 | prefix | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | it2 | postfix | blind, freeze recorded with the items | yes | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 10:54:51 | passes |
| C | it3 | post3 | repair source | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 11:12:06 | passes |
| C | it4 | post4 | in-distribution | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 10:46:36 | 2026-12-14 11:39:38 | passes |
| C | llmv0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 10:46:36 | 2026-12-14 13:42:05 | passes |
| C | llmv1 | llmv1 | in-distribution | no | 2026-12-14 16:59:53 | paper | 2026-12-14 10:46:36 | 2026-12-16 11:09:27 | passes |
| D | base | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | it1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | it2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | it3 | it3 | blind, freeze recorded with the items | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:18:56 | passes |
| D | it4 | post4 | repair source | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 11:12:06 | 2026-12-14 11:39:38 | passes |
| D | llmv0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 11:12:06 | 2026-12-14 13:42:05 | passes |
| D | llmv1 | llmv1 | in-distribution | no | 2026-12-14 16:59:53 | paper | 2026-12-14 11:12:06 | 2026-12-16 11:09:27 | passes |
| E | base | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | it1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | it2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | it3 | it3 | blind | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | it4 | it4 | blind | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 11:52:30 | 2026-12-14 12:04:10 | passes |
| E | llmv0 | llmv0 | in-distribution | no | 2026-12-14 13:12:39 | paper | 2026-12-14 11:52:30 | 2026-12-14 13:42:05 | passes |
| E | llmv1 | llmv1 | in-distribution | no | 2026-12-14 16:59:53 | paper | 2026-12-14 11:52:30 | 2026-12-16 11:09:27 | passes |
| F | base | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | it1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | it2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | it3 | it3 | blind | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | it4 | it4 | blind | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-14 14:59:18 | 2026-12-14 15:13:07 | passes |
| F | llmv0 | llmv0 | blind | no | 2026-12-14 13:12:39 | paper | 2026-12-14 14:59:18 | 2026-12-14 15:16:58 | passes |
| F | llmv1 | llmv1 | repair source | no | 2026-12-14 16:59:53 | paper | 2026-12-14 14:59:18 | 2026-12-16 11:09:27 | passes |
| G | base | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-16 11:22:48 | 2026-12-16 11:24:25 | passes |
| G | it1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-16 11:22:48 | 2026-12-16 11:24:25 | passes |
| G | it2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-16 11:22:48 | 2026-12-16 11:24:25 | passes |
| G | it3 | it3 | blind | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-16 11:22:48 | 2026-12-16 11:24:25 | passes |
| G | it4 | it4 | blind | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-16 11:22:48 | 2026-12-16 11:24:25 | passes |
| G | llmv0 | llmv0 | blind | no | 2026-12-14 13:12:39 | paper | 2026-12-16 11:22:48 | 2026-12-16 11:31:36 | passes |
| G | llmv1 | llmv1 | blind | no | 2026-12-14 16:59:53 | paper | 2026-12-16 11:22:48 | 2026-12-16 11:31:36 | passes |
| H | base | base | blind | no | 2026-12-04 10:22:44 | software | 2026-12-16 11:32:45 | 2026-12-16 11:33:58 | passes |
| H | it1 | it1 | blind | no | 2026-12-14 10:02:02 | paper (hash in a commit message) | 2026-12-16 11:32:45 | 2026-12-16 11:33:58 | passes |
| H | it2 | it2 | blind | no | 2026-12-14 10:46:36 | paper (hash in a commit message) | 2026-12-16 11:32:45 | 2026-12-16 11:33:58 | passes |
| H | it3 | it3 | blind | no | 2026-12-14 11:12:06 | paper (hash in a commit message) | 2026-12-16 11:32:45 | 2026-12-16 11:33:58 | passes |
| H | it4 | it4 | blind | no | 2026-12-14 11:39:38 | paper (hash in a commit message) | 2026-12-16 11:32:45 | 2026-12-16 11:33:58 | passes |
| H | llmv0 | llmv0 | blind | no | 2026-12-14 13:12:39 | paper | 2026-12-16 11:32:45 | 2026-12-16 11:45:53 | passes |
| H | llmv1 | llmv1 | blind | no | 2026-12-14 16:59:53 | paper | 2026-12-16 11:32:45 | 2026-12-16 11:45:53 | passes |

56 of 56 cells pass; the module registry is identical in all five rule-planner versions: yes.

## GitHub push record (independent of the committer's clock)

Fetched 2026-12-16T17:23:46Z; 12 push events. For each commit below, the earliest push whose head contains it.

| what | commit | earliest GitHub push containing it (UTC) |
|---|---|---|
| set A items | 0bb14be | 2026-12-13T15:52:35Z |
| set B items | 9b620e7 | 2026-12-14T04:15:53Z |
| set C items | 20771a9 | 2026-12-14T04:15:53Z |
| set D items | ff15395 | 2026-12-14T04:15:53Z |
| set E items | ad5e5b3 | 2026-12-14T04:15:53Z |
| set F items | c8d5f0d | 2026-12-14T07:36:07Z |
| set G items | 7996634 | on the remote branch when fetched (no earlier push event retained) |
| set H items | 60d20be | on the remote branch when fetched (no earlier push event retained) |
| set C pre-registration | 20771a9 | 2026-12-14T04:15:53Z |
| set D pre-registration | 98a7dbf | 2026-12-14T04:15:53Z |
| set E pre-registration | ad5e5b3 | 2026-12-14T04:15:53Z |
| set F pre-registration | c8d5f0d | 2026-12-14T07:36:07Z |
| set G pre-registration | d080ba8 | on the remote branch when fetched (no earlier push event retained) |
| set H pre-registration | d080ba8 | on the remote branch when fetched (no earlier push event retained) |
| base frozen | 73d5fd4 | None |
| it1 frozen | 7903c73 | 2026-12-14T04:15:53Z |
| it2 frozen | 20771a9 | 2026-12-14T04:15:53Z |
| it3 frozen | ff15395 | 2026-12-14T04:15:53Z |
| it4 frozen | a1e7dac | 2026-12-14T04:15:53Z |
| llmv0 frozen | 14d8b8e | 2026-12-14T07:36:07Z |
| llmv1 frozen | 3b6994f | on the remote branch when fetched (no earlier push event retained) |
