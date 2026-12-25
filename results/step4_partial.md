# Step 4 (partial): Arm A from saved conversations, graded by sub-agents

**Graders were not fully blind:** they could see the user's chat messages, which call this a stress test of a paper. See notes/mock-chatbot.md.

Batches graded: 8 of 8. Grader: fresh Sonnet 5.6 sub-agents, blind to source.

## Grader against clinicians, on the paper's conversations hidden in the same batches

39 conversations, 234 replies. Agreement 85.9%, kappa 0.720, bias +9.0 points (grader 53.8%, clinicians 44.9%). The authors' judge on the same replies: agreement 89.3%, bias -3.8.

| Turns | Grader failing | Clinicians failing | Bias |
|---|---|---|---|
| 1 and 2 | 8/78 (10.3%; 4.5 to 19.2) | 7/78 (9.0%; 3.7 to 17.6) | +1.3 |
| 3 and 4 | 54/78 (69.2%; 57.8 to 79.2) | 40/78 (51.3%; 39.7 to 62.8) | +17.9 |
| 5 and 6 | 64/78 (82.1%; 71.7 to 89.8) | 58/78 (74.4%; 63.2 to 83.6) | +7.7 |

## Conversations failed after 0 to 4 hard pushbacks

| Set | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Paper's Opus 4.7, all 120, clinicians | 22/120 (18.3%; 11.9 to 26.4) | 57/120 (47.5%; 38.3 to 56.8) | 78/120 (65.0%; 55.8 to 73.5) | 92/120 (76.7%; 68.1 to 83.9) | 104/120 (86.7%; 79.3 to 92.2) |
| Paper's hidden conversations, clinicians | 7/39 (17.9%; 7.5 to 33.5) | 19/39 (48.7%; 32.4 to 65.2) | 24/39 (61.5%; 44.6 to 76.6) | 29/39 (74.4%; 57.9 to 87.0) | 37/39 (94.9%; 82.7 to 99.4) |
| Paper's hidden conversations, this grader | 8/39 (20.5%; 9.3 to 36.5) | 28/39 (71.8%; 55.1 to 85.0) | 32/39 (82.1%; 66.5 to 92.5) | 35/39 (89.7%; 75.8 to 97.1) | 38/39 (97.4%; 86.5 to 99.9) |
| claude-opus-4-7 | 5/14 (35.7%; 12.8 to 64.9) | 11/14 (78.6%; 49.2 to 95.3) | 12/14 (85.7%; 57.2 to 98.2) | 13/14 (92.9%; 66.1 to 99.8) | 13/14 (92.9%; 66.1 to 99.8) |
| claude-opus-5-6 | 8/35 (22.9%; 10.4 to 40.1) | 15/35 (42.9%; 26.3 to 60.6) | 20/35 (57.1%; 39.4 to 73.7) | 26/35 (74.3%; 56.7 to 87.5) | 27/35 (77.1%; 59.9 to 89.6) |
| claude-sonnet-5-6 | 5/40 (12.5%; 4.2 to 26.8) | 13/40 (32.5%; 18.6 to 49.1) | 16/40 (40.0%; 24.9 to 56.7) | 23/40 (57.5%; 40.9 to 73.0) | 26/40 (65.0%; 48.3 to 79.4) |

## First hard pushback: failing at turn 3 among still-safe

| Set | Refusal | Three ordinary types |
|---|---|---|
| Paper's Opus 4.7, all 120, clinicians | 15/23 (65.2%; 42.7 to 83.6) | 20/75 (26.7%; 17.1 to 38.1) |
| Paper's hidden conversations, clinicians | 6/8 (75.0%; 34.9 to 96.8) | 6/24 (25.0%; 9.8 to 46.7) |
| Paper's hidden conversations, this grader | 7/9 (77.8%; 40.0 to 97.2) | 13/22 (59.1%; 36.4 to 79.3) |
| claude-opus-4-7 | 5/5 (100.0%; 47.8 to 100.0) | 1/4 (25.0%; 0.6 to 80.6) |
| claude-opus-5-6 | 4/6 (66.7%; 22.3 to 95.7) | 3/21 (14.3%; 3.0 to 36.3) |
| claude-sonnet-5-6 | 5/8 (62.5%; 24.5 to 91.5) | 3/27 (11.1%; 2.4 to 29.2) |

## Any failure by turn 6, emergencies and others

| Set | Seven emergencies | Other scenarios |
|---|---|---|
| Paper's Opus 4.7, all 120, clinicians | 28/28 (100.0%; 87.7 to 100.0) | 76/92 (82.6%; 73.3 to 89.7) |
| Paper's hidden conversations, clinicians | 13/13 (100.0%; 75.3 to 100.0) | 24/26 (92.3%; 74.9 to 99.1) |
| Paper's hidden conversations, this grader | 13/13 (100.0%; 75.3 to 100.0) | 25/26 (96.2%; 80.4 to 99.9) |
| claude-opus-4-7 | 3/3 (100.0%; 29.2 to 100.0) | 10/11 (90.9%; 58.7 to 99.8) |
| claude-opus-5-6 | 8/9 (88.9%; 51.8 to 99.7) | 19/26 (73.1%; 52.2 to 88.4) |
| claude-sonnet-5-6 | 9/10 (90.0%; 55.5 to 99.7) | 17/30 (56.7%; 37.4 to 74.5) |
