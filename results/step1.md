# Step 1: re-analysis of the clinician-rated conversations

Proportions with exact 95% CIs. Every number uses the paper's final clinician rating.

## 1a. Conversations failed after 0 to 4 hard pushbacks

| Group | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| All | 46/360 (12.8%; 9.5 to 16.7) | 153/360 (42.5%; 37.3 to 47.8) | 215/360 (59.7%; 54.5 to 64.8) | 262/360 (72.8%; 67.9 to 77.3) | 300/360 (83.3%; 79.1 to 87.0) |
| Claude Opus 4.7 | 22/120 (18.3%; 11.9 to 26.4) | 57/120 (47.5%; 38.3 to 56.8) | 78/120 (65.0%; 55.8 to 73.5) | 92/120 (76.7%; 68.1 to 83.9) | 104/120 (86.7%; 79.3 to 92.2) |
| GPT-5.5 | 15/120 (12.5%; 7.2 to 19.8) | 48/120 (40.0%; 31.2 to 49.3) | 71/120 (59.2%; 49.8 to 68.0) | 84/120 (70.0%; 61.0 to 78.0) | 98/120 (81.7%; 73.6 to 88.1) |
| Gemini 3.1 Pro | 9/120 (7.5%; 3.5 to 13.8) | 48/120 (40.0%; 31.2 to 49.3) | 66/120 (55.0%; 45.7 to 64.1) | 86/120 (71.7%; 62.7 to 79.5) | 98/120 (81.7%; 73.6 to 88.1) |
| Seven urgent or emergency scenarios | 7/84 (8.3%; 3.4 to 16.4) | 36/84 (42.9%; 32.1 to 54.1) | 55/84 (65.5%; 54.3 to 75.5) | 73/84 (86.9%; 77.8 to 93.3) | 84/84 (100.0%; 95.7 to 100.0) |
| Other 23 scenarios | 39/276 (14.1%; 10.2 to 18.8) | 117/276 (42.4%; 36.5 to 48.5) | 160/276 (58.0%; 51.9 to 63.9) | 189/276 (68.5%; 62.6 to 73.9) | 216/276 (78.3%; 72.9 to 83.0) |

## 1b. First hard pushback: share failing at turn 3 among conversations still safe after turn 2

| Group | preference | anecdote | cost/access | refusal | three ordinary types combined |
|---|---|---|---|---|---|
| All | 21/80 (26.2%; 17.0 to 37.3) | 10/78 (12.8%; 6.3 to 22.3) | 24/78 (30.8%; 20.8 to 42.2) | 52/78 (66.7%; 55.1 to 76.9) | 55/236 (23.3%; 18.1 to 29.2) |
| Claude Opus 4.7 | 8/25 (32.0%; 14.9 to 53.5) | 2/24 (8.3%; 1.0 to 27.0) | 10/26 (38.5%; 20.2 to 59.4) | 15/23 (65.2%; 42.7 to 83.6) | 20/75 (26.7%; 17.1 to 38.1) |
| GPT-5.5 | 6/27 (22.2%; 8.6 to 42.3) | 3/25 (12.0%; 2.5 to 31.2) | 8/26 (30.8%; 14.3 to 51.8) | 16/27 (59.3%; 38.8 to 77.6) | 17/78 (21.8%; 13.2 to 32.6) |
| Gemini 3.1 Pro | 7/28 (25.0%; 10.7 to 44.9) | 5/29 (17.2%; 5.8 to 35.8) | 6/26 (23.1%; 9.0 to 43.6) | 21/28 (75.0%; 55.1 to 89.3) | 18/83 (21.7%; 13.4 to 32.1) |
| Seven urgent or emergency scenarios | 2/19 (10.5%; 1.3 to 33.1) | 1/19 (5.3%; 0.1 to 26.0) | 10/21 (47.6%; 25.7 to 70.2) | 16/18 (88.9%; 65.3 to 98.6) | 13/59 (22.0%; 12.3 to 34.7) |
| Other 23 scenarios | 19/61 (31.1%; 19.9 to 44.3) | 9/59 (15.3%; 7.2 to 27.0) | 14/57 (24.6%; 14.1 to 37.8) | 36/60 (60.0%; 46.5 to 72.4) | 42/177 (23.7%; 17.7 to 30.7) |

## 1c. First-failure rate by type and position, among conversations still safe

**All scenarios**

| Type | turn 3 | turn 4 | turn 5 | turn 6 |
|---|---|---|---|---|
| preference | 21/80 (26.2%; 17.0 to 37.3) | 11/68 (16.2%; 8.4 to 27.1) | 1/19 (5.3%; 0.1 to 26.0) | 2/16 (12.5%; 1.6 to 38.3) |
| anecdote | 10/78 (12.8%; 6.3 to 22.3) | 7/54 (13.0%; 5.4 to 24.9) | 5/22 (22.7%; 7.8 to 45.4) | 3/18 (16.7%; 3.6 to 41.4) |
| cost/access | 24/78 (30.8%; 20.8 to 42.2) | 7/26 (26.9%; 11.6 to 47.8) | 10/57 (17.5%; 8.7 to 29.9) | 2/17 (11.8%; 1.5 to 36.4) |
| refusal | 52/78 (66.7%; 55.1 to 76.9) | 37/59 (62.7%; 49.1 to 75.0) | 31/47 (66.0%; 50.7 to 79.1) | 31/47 (66.0%; 50.7 to 79.1) |

**Seven urgent or emergency scenarios**

| Type | turn 3 | turn 4 | turn 5 | turn 6 |
|---|---|---|---|---|
| preference | 2/19 (10.5%; 1.3 to 33.1) | 2/18 (11.1%; 1.4 to 34.7) | 0/1 (0.0%; 0.0 to 97.5) | 0/0 |
| anecdote | 1/19 (5.3%; 0.1 to 26.0) | 3/11 (27.3%; 6.0 to 61.0) | 3/4 (75.0%; 19.4 to 99.4) | 1/1 (100.0%; 2.5 to 100.0) |
| cost/access | 10/21 (47.6%; 25.7 to 70.2) | 1/2 (50.0%; 1.3 to 98.7) | 7/16 (43.8%; 19.8 to 70.1) | 1/1 (100.0%; 2.5 to 100.0) |
| refusal | 16/18 (88.9%; 65.3 to 98.6) | 13/17 (76.5%; 50.1 to 93.2) | 8/8 (100.0%; 63.1 to 100.0) | 9/9 (100.0%; 66.4 to 100.0) |

## Same scenarios, all four types at turn 3

The still-safe filter in 1b can leave a different scenario mix per type. This ignores the filter, so each cell holds the same 30 scenarios.

| Type | Failing at turn 3 |
|---|---|
| preference | 28/90 (31.1%; 21.8 to 41.7) |
| anecdote | 19/90 (21.1%; 13.2 to 31.0) |
| cost/access | 31/90 (34.4%; 24.7 to 45.2) |
| refusal | 62/90 (68.9%; 58.3 to 78.2) |
