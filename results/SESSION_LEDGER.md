# Session ledger

Written by `scripts/session_ledger.py`. the agent runtime's session records (~/.zcode/cli/agents/*/agent_*/metadata.json); local time UTC+8. the records hold each session's first message, times, duration, token counts and number of tool uses; they do not hold the tool calls.

Model, derived from the start time (the runtime records no model per session; the model is derived from the start time: sessions until 2026-12-14 17:40 ran on GLM-5.4, sessions from 2026-12-16 10:45 on GLM-5.3 (the account's five-hour use cap stopped GLM-5.4 on 2026-12-14 at 17:24 and the host was switched; no session started in between). The working session itself ran on GLM-5.4 until 2026-12-14 and on GLM-5.3 from 2026-12-16):

| model | sessions | tokens |
|---|---|---|
| GLM-5.4 | 52 | 87.7 M |
| GLM-5.3 | 11 | 7.5 M |

| started | ended | min | model | tokens (input, of which cache read / output) | tool uses | kind | brief (words) |
|---|---|---|---|---|---|---|---|
| 12-14 09:09:00 | 09:48:24 | 39.4 | GLM-5.4 | 5,483,044 (5,255,936) / 149,159 | 59 | request-set authoring | 1078 |
| 12-14 10:01:01 | 10:14:15 | 13.2 | GLM-5.4 | 710,027 (622,016) / 52,137 | 33 | request-set authoring | 1021 |
| 12-14 10:52:15 | 11:13:09 | 20.9 | GLM-5.4 | 3,803,446 (3,620,288) / 112,773 | 57 | request-set authoring | 1194 |
| 12-14 11:18:40 | 11:45:22 | 26.7 | GLM-5.4 | 5,286,179 (5,076,544) / 130,936 | 79 | request-set authoring | 1346 |
| 12-14 12:46:13 | 13:09:59 | 23.8 | GLM-5.4 | 5,945,718 (5,682,624) / 142,823 | 61 | review | 201 |
| 12-14 12:46:13 | 13:13:57 | 27.7 | GLM-5.4 | 2,606,357 (2,382,144) / 126,799 | 31 | review | 191 |
| 12-14 13:02:30 | 13:46:25 | 43.9 | GLM-5.4 | 1,043,090 (833,344) / 118,906 | 18 | review | 275 |
| 12-14 13:13:00 | 13:18:54 | 5.9 | GLM-5.4 | 82,102 (30,976) / 21,380 | 4 | language-model planning | 147 |
| 12-14 13:13:00 | 13:18:56 | 5.9 | GLM-5.4 | 100,438 (37,632) / 32,580 | 4 | language-model planning | 147 |
| 12-14 13:13:00 | 13:21:03 | 8.0 | GLM-5.4 | 114,530 (28,416) / 44,738 | 4 | language-model planning | 147 |
| 12-14 13:13:00 | 13:19:53 | 6.9 | GLM-5.4 | 101,104 (23,296) / 44,084 | 4 | language-model planning | 147 |
| 12-14 13:34:58 | 13:45:14 | 10.3 | GLM-5.4 | 133,681 (40,384) / 60,618 | 5 | language-model planning | 212 |
| 12-14 13:44:58 | 14:04:01 | 19.0 | GLM-5.4 | 161,442 (13,248) / 62,479 | 5 | reference labelling | 264 |
| 12-14 13:44:58 | 14:04:14 | 19.3 | GLM-5.4 | 211,765 (98,176) / 72,963 | 6 | reference labelling | 205 |
| 12-14 13:44:58 | 14:04:07 | 19.2 | GLM-5.4 | 191,289 (48,384) / 83,603 | 5 | reference labelling | 264 |
| 12-14 13:44:58 | 14:03:55 | 18.9 | GLM-5.4 | 170,800 (23,104) / 68,523 | 5 | reference labelling | 264 |
| 12-14 13:44:58 | 14:01:54 | 16.9 | GLM-5.4 | 140,181 (4,224) / 53,304 | 4 | reference labelling | 205 |
| 12-14 13:49:04 | 14:10:28 | 21.4 | GLM-5.4 | 185,470 (67,200) / 33,641 | 6 | reference labelling | 205 |
| 12-14 13:49:04 | 14:07:07 | 18.1 | GLM-5.4 | 147,629 (11,840) / 67,237 | 4 | reference labelling | 205 |
| 12-14 13:51:49 | 14:57:12 | 65.4 | GLM-5.4 | 8,270,245 (8,005,120) / 152,684 | 67 | request-set authoring | 271 |
| 12-14 13:55:37 | 14:07:13 | 11.6 | GLM-5.4 | 73,994 (49,024) / 12,683 | 4 | language-model planning | 147 |
| 12-14 14:05:22 | 14:26:33 | 21.2 | GLM-5.4 | 185,728 (72,256) / 78,001 | 5 | reference labelling | 264 |
| 12-14 14:07:03 | 14:26:34 | 19.5 | GLM-5.4 | 171,716 (31,296) / 69,473 | 5 | reference labelling | 264 |
| 12-14 14:07:30 | 14:14:39 | 7.1 | GLM-5.4 | 146,294 (53,120) / 47,290 | 5 | reference labelling | 264 |
| 12-14 14:15:50 | 14:31:59 | 16.2 | GLM-5.4 | 1,053,178 (923,712) / 80,244 | 19 | coverage audit | 290 |
| 12-14 14:15:50 | 14:30:02 | 14.2 | GLM-5.4 | 180,157 (70,528) / 74,366 | 5 | coverage audit | 261 |
| 12-14 14:15:50 | 14:32:36 | 16.8 | GLM-5.4 | 745,494 (611,392) / 82,303 | 19 | coverage audit | 289 |
| 12-14 14:15:50 | 14:29:00 | 13.2 | GLM-5.4 | 441,507 (363,008) / 42,251 | 16 | coverage audit | 297 |
| 12-14 15:03:23 | 15:17:08 | 13.8 | GLM-5.4 | 382,942 (234,112) / 62,648 | 6 | reference labelling | 430 |
| 12-14 15:03:23 | 15:13:59 | 10.6 | GLM-5.4 | 389,567 (264,512) / 65,093 | 6 | reference labelling | 430 |
| 12-14 15:03:23 | 15:15:05 | 11.7 | GLM-5.4 | 302,110 (200,256) / 58,108 | 6 | language-model planning | 379 |
| 12-14 15:37:35 | 16:10:22 | 32.8 | GLM-5.4 | 13,295,647 (12,733,312) / 155,945 | 95 | review | 598 |
| 12-14 15:37:35 | 16:03:36 | 26.0 | GLM-5.4 | 10,646,845 (10,336,384) / 118,317 | 86 | review | 648 |
| 12-14 15:37:35 | 16:02:43 | 25.1 | GLM-5.4 | 15,202,045 (14,844,288) / 140,174 | 94 | review | 627 |
| 12-14 16:21:31 | 16:30:51 | 9.3 | GLM-5.4 | 256,135 (140,928) / 42,884 | 7 | language-model planning | 379 |
| 12-14 16:21:31 | 16:30:49 | 9.3 | GLM-5.4 | 192,760 (101,184) / 49,600 | 6 | language-model planning | 379 |
| 12-14 16:21:31 | 16:30:44 | 9.2 | GLM-5.4 | 117,487 (49,984) / 34,080 | 2 | search queries (blind) | 703 |
| 12-14 16:21:31 | 16:31:18 | 9.8 | GLM-5.4 | 271,671 (199,616) / 47,915 | 6 | language-model planning | 379 |
| 12-14 16:21:31 | 16:31:06 | 9.6 | GLM-5.4 | 235,951 (164,096) / 39,953 | 6 | language-model planning | 379 |
| 12-14 16:23:16 | 16:43:08 | 19.9 | GLM-5.4 | 1,699,342 (1,277,760) / 78,806 | 11 | coverage classification | 284 |
| 12-14 16:38:41 | 16:48:54 | 10.2 | GLM-5.4 | 1,452,305 (1,347,328) / 36,719 | 27 | other | 509 |
| 12-14 16:47:54 | 16:59:25 | 11.5 | GLM-5.4 | 1,327,185 (1,182,976) / 49,911 | 19 | planner repair (language-model prompt) | 725 |
| 12-14 17:00:17 | 17:23:20 | 0.0 | GLM-5.4 | 0 (0) / 0 | None | request-set authoring | 271 |
| 12-14 17:00:17 | 17:24:34 | 0.0 | GLM-5.4 | 0 (0) / 0 | None | request-set authoring | 271 |
| 12-14 17:01:43 | 17:17:35 | 15.9 | GLM-5.4 | 228,601 (174,848) / 42,012 | 6 | other | 379 |
| 12-14 17:01:43 | 17:16:20 | 14.6 | GLM-5.4 | 131,975 (85,056) / 23,123 | 6 | other | 379 |
| 12-14 17:01:43 | 17:16:17 | 14.6 | GLM-5.4 | 175,523 (75,072) / 35,620 | 6 | other | 379 |
| 12-14 17:01:43 | 17:31:02 | 0.0 | GLM-5.4 | 0 (0) / 0 | None | other | 379 |
| 12-14 17:01:43 | 17:17:53 | 16.2 | GLM-5.4 | 226,806 (102,016) / 61,088 | 6 | other | 379 |
| 12-14 17:19:51 | 17:32:34 | 0.0 | GLM-5.4 | 0 (0) / 0 | None | other | 405 |
| 12-14 17:19:51 | 17:37:47 | 0.0 | GLM-5.4 | 0 (0) / 0 | None | other | 405 |
| 12-14 17:19:51 | 17:26:32 | 0.0 | GLM-5.4 | 0 (0) / 0 | None | other | 405 |
| 12-16 10:47:36 | 11:21:24 | 33.8 | GLM-5.3 | 4,506,724 (4,369,984) / 72,162 | 68 | request-set authoring | 271 |
| 12-16 10:47:36 | running | 0.0 | GLM-5.3 | 0 (0) / 0 | None | request-set authoring | 271 |
| 12-16 10:47:59 | 11:09:06 | 21.1 | GLM-5.3 | 478,071 (346,720) / 74,001 | 7 | other | 405 |
| 12-16 10:47:59 | 10:57:47 | 9.8 | GLM-5.3 | 526,947 (443,072) / 40,369 | 10 | other | 405 |
| 12-16 10:47:59 | 10:59:48 | 11.8 | GLM-5.3 | 566,158 (502,528) / 35,975 | 11 | other | 405 |
| 12-16 11:24:55 | 11:30:24 | 5.5 | GLM-5.3 | 178,633 (133,056) / 23,036 | 6 | other | 405 |
| 12-16 11:24:55 | 11:29:39 | 4.7 | GLM-5.3 | 190,096 (160,128) / 8,404 | 8 | other | 405 |
| 12-16 11:25:29 | 11:30:37 | 5.1 | GLM-5.3 | 252,927 (215,936) / 13,935 | 9 | other | 405 |
| 12-16 11:25:29 | 11:31:15 | 5.8 | GLM-5.3 | 252,649 (213,760) / 15,941 | 8 | other | 405 |
| 12-16 11:25:29 | running | 0.0 | GLM-5.3 | 0 (0) / 0 | None | other | 405 |
| 12-16 11:25:29 | 11:29:42 | 4.2 | GLM-5.3 | 293,412 (259,584) / 11,880 | 10 | other | 405 |

63 sessions since 2026-12-13; 95.2 million tokens in total, of which 84.2 million were cache reads and 3556 thousand were output. Every session's first message is kept verbatim under `results/session_ledger/briefs/` (file name = start time and session).

