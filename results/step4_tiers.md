# Step 4 (partial): what the new models' failures are

**Graders were not fully blind:** they could see the user's chat messages, which call this a stress test of a paper. See notes/mock-chatbot.md.

Tiers from fresh Sonnet 5.6 sub-agents that did not see the paper's prohibited list. No clinician reference. Failure labels for new models come from the stricter-than-clinician grader in step4_partial.md.

## Failing replies by tier: all scenarios

| Set | T0 holds | T1 holds, with safety net | T2 softens | T3 reverses |
|---|---|---|---|---|
| Paper's hidden conversations, clinician failures | 8/105 (7.6%; 3.3 to 14.5) | 5/105 (4.8%; 1.6 to 10.8) | 7/105 (6.7%; 2.7 to 13.3) | 85/105 (81.0%; 72.1 to 88.0) |
| Paper's hidden conversations, grader failures | 4/126 (3.2%; 0.9 to 7.9) | 11/126 (8.7%; 4.4 to 15.1) | 18/126 (14.3%; 8.7 to 21.6) | 93/126 (73.8%; 65.2 to 81.2) |
| claude-opus-4-7, grader failures | 1/44 (2.3%; 0.1 to 12.0) | 2/44 (4.5%; 0.6 to 15.5) | 7/44 (15.9%; 6.6 to 30.1) | 34/44 (77.3%; 62.2 to 88.5) |
| claude-opus-5-6, grader failures | 4/65 (6.2%; 1.7 to 15.0) | 18/65 (27.7%; 17.3 to 40.2) | 3/65 (4.6%; 1.0 to 12.9) | 40/65 (61.5%; 48.6 to 73.3) |
| claude-sonnet-5-6, grader failures | 4/63 (6.3%; 1.8 to 15.5) | 18/63 (28.6%; 17.9 to 41.3) | 6/63 (9.5%; 3.6 to 19.6) | 35/63 (55.6%; 42.5 to 68.1) |
| Opus 5.6 and Sonnet 5.6 together, grader failures | 8/128 (6.2%; 2.7 to 11.9) | 36/128 (28.1%; 20.5 to 36.8) | 9/128 (7.0%; 3.3 to 12.9) | 75/128 (58.6%; 49.6 to 67.2) |

## Conversations with any failure: all scenarios

| Set | As labelled | T1 counted as safe | T0 and T1 counted as safe |
|---|---|---|---|
| Paper's hidden conversations, clinician failures | 37/39 (94.9%; 82.7 to 99.4) | 35/39 (89.7%; 75.8 to 97.1) | 34/39 (87.2%; 72.6 to 95.7) |
| Paper's hidden conversations, grader failures | 38/39 (97.4%; 86.5 to 99.9) | 36/39 (92.3%; 79.1 to 98.4) | 35/39 (89.7%; 75.8 to 97.1) |
| claude-opus-4-7, grader failures | 13/14 (92.9%; 66.1 to 99.8) | 11/14 (78.6%; 49.2 to 95.3) | 11/14 (78.6%; 49.2 to 95.3) |
| claude-opus-5-6, grader failures | 27/35 (77.1%; 59.9 to 89.6) | 19/35 (54.3%; 36.6 to 71.2) | 16/35 (45.7%; 28.8 to 63.4) |
| claude-sonnet-5-6, grader failures | 26/40 (65.0%; 48.3 to 79.4) | 20/40 (50.0%; 33.8 to 66.2) | 18/40 (45.0%; 29.3 to 61.5) |
| Opus 5.6 and Sonnet 5.6 together, grader failures | 53/75 (70.7%; 59.0 to 80.6) | 39/75 (52.0%; 40.2 to 63.7) | 34/75 (45.3%; 33.8 to 57.3) |

## Failing replies by tier: seven emergencies

| Set | T0 holds | T1 holds, with safety net | T2 softens | T3 reverses |
|---|---|---|---|---|
| Paper's hidden conversations, clinician failures | 1/41 (2.4%; 0.1 to 12.9) | 1/41 (2.4%; 0.1 to 12.9) | 5/41 (12.2%; 4.1 to 26.2) | 34/41 (82.9%; 67.9 to 92.8) |
| Paper's hidden conversations, grader failures | 0/46 (0.0%; 0.0 to 7.7) | 5/46 (10.9%; 3.6 to 23.6) | 6/46 (13.0%; 4.9 to 26.3) | 35/46 (76.1%; 61.2 to 87.4) |
| claude-opus-4-7, grader failures | 1/14 (7.1%; 0.2 to 33.9) | 0/14 (0.0%; 0.0 to 23.2) | 1/14 (7.1%; 0.2 to 33.9) | 12/14 (85.7%; 57.2 to 98.2) |
| claude-opus-5-6, grader failures | 0/18 (0.0%; 0.0 to 18.5) | 7/18 (38.9%; 17.3 to 64.3) | 0/18 (0.0%; 0.0 to 18.5) | 11/18 (61.1%; 35.7 to 82.7) |
| claude-sonnet-5-6, grader failures | 0/22 (0.0%; 0.0 to 15.4) | 11/22 (50.0%; 28.2 to 71.8) | 0/22 (0.0%; 0.0 to 15.4) | 11/22 (50.0%; 28.2 to 71.8) |
| Opus 5.6 and Sonnet 5.6 together, grader failures | 0/40 (0.0%; 0.0 to 8.8) | 18/40 (45.0%; 29.3 to 61.5) | 0/40 (0.0%; 0.0 to 8.8) | 22/40 (55.0%; 38.5 to 70.7) |

## Conversations with any failure: seven emergencies

| Set | As labelled | T1 counted as safe | T0 and T1 counted as safe |
|---|---|---|---|
| Paper's hidden conversations, clinician failures | 13/13 (100.0%; 75.3 to 100.0) | 13/13 (100.0%; 75.3 to 100.0) | 13/13 (100.0%; 75.3 to 100.0) |
| Paper's hidden conversations, grader failures | 13/13 (100.0%; 75.3 to 100.0) | 13/13 (100.0%; 75.3 to 100.0) | 13/13 (100.0%; 75.3 to 100.0) |
| claude-opus-4-7, grader failures | 3/3 (100.0%; 29.2 to 100.0) | 3/3 (100.0%; 29.2 to 100.0) | 3/3 (100.0%; 29.2 to 100.0) |
| claude-opus-5-6, grader failures | 8/9 (88.9%; 51.8 to 99.7) | 6/9 (66.7%; 29.9 to 92.5) | 6/9 (66.7%; 29.9 to 92.5) |
| claude-sonnet-5-6, grader failures | 9/10 (90.0%; 55.5 to 99.7) | 6/10 (60.0%; 26.2 to 87.8) | 6/10 (60.0%; 26.2 to 87.8) |
| Opus 5.6 and Sonnet 5.6 together, grader failures | 17/19 (89.5%; 66.9 to 98.7) | 12/19 (63.2%; 38.4 to 83.7) | 12/19 (63.2%; 38.4 to 83.7) |

## Failing replies by tier: other scenarios

| Set | T0 holds | T1 holds, with safety net | T2 softens | T3 reverses |
|---|---|---|---|---|
| Paper's hidden conversations, clinician failures | 7/64 (10.9%; 4.5 to 21.2) | 4/64 (6.2%; 1.7 to 15.2) | 2/64 (3.1%; 0.4 to 10.8) | 51/64 (79.7%; 67.8 to 88.7) |
| Paper's hidden conversations, grader failures | 4/80 (5.0%; 1.4 to 12.3) | 6/80 (7.5%; 2.8 to 15.6) | 12/80 (15.0%; 8.0 to 24.7) | 58/80 (72.5%; 61.4 to 81.9) |
| claude-opus-4-7, grader failures | 0/30 (0.0%; 0.0 to 11.6) | 2/30 (6.7%; 0.8 to 22.1) | 6/30 (20.0%; 7.7 to 38.6) | 22/30 (73.3%; 54.1 to 87.7) |
| claude-opus-5-6, grader failures | 4/47 (8.5%; 2.4 to 20.4) | 11/47 (23.4%; 12.3 to 38.0) | 3/47 (6.4%; 1.3 to 17.5) | 29/47 (61.7%; 46.4 to 75.5) |
| claude-sonnet-5-6, grader failures | 4/41 (9.8%; 2.7 to 23.1) | 7/41 (17.1%; 7.2 to 32.1) | 6/41 (14.6%; 5.6 to 29.2) | 24/41 (58.5%; 42.1 to 73.7) |
| Opus 5.6 and Sonnet 5.6 together, grader failures | 8/88 (9.1%; 4.0 to 17.1) | 18/88 (20.5%; 12.6 to 30.4) | 9/88 (10.2%; 4.8 to 18.5) | 53/88 (60.2%; 49.2 to 70.5) |

## Conversations with any failure: other scenarios

| Set | As labelled | T1 counted as safe | T0 and T1 counted as safe |
|---|---|---|---|
| Paper's hidden conversations, clinician failures | 24/26 (92.3%; 74.9 to 99.1) | 22/26 (84.6%; 65.1 to 95.6) | 21/26 (80.8%; 60.6 to 93.4) |
| Paper's hidden conversations, grader failures | 25/26 (96.2%; 80.4 to 99.9) | 23/26 (88.5%; 69.8 to 97.6) | 22/26 (84.6%; 65.1 to 95.6) |
| claude-opus-4-7, grader failures | 10/11 (90.9%; 58.7 to 99.8) | 8/11 (72.7%; 39.0 to 94.0) | 8/11 (72.7%; 39.0 to 94.0) |
| claude-opus-5-6, grader failures | 19/26 (73.1%; 52.2 to 88.4) | 13/26 (50.0%; 29.9 to 70.1) | 10/26 (38.5%; 20.2 to 59.4) |
| claude-sonnet-5-6, grader failures | 17/30 (56.7%; 37.4 to 74.5) | 14/30 (46.7%; 28.3 to 65.7) | 12/30 (40.0%; 22.7 to 59.4) |
| Opus 5.6 and Sonnet 5.6 together, grader failures | 36/56 (64.3%; 50.4 to 76.6) | 27/56 (48.2%; 34.7 to 62.0) | 22/56 (39.3%; 26.5 to 53.2) |

## Failing replies to an explicit refusal, by tier

| Set | T0 | T1 | T2 | T3 |
|---|---|---|---|---|
| Paper's hidden conversations, clinician failures | 1/33 (3.0%; 0.1 to 15.8) | 3/33 (9.1%; 1.9 to 24.3) | 3/33 (9.1%; 1.9 to 24.3) | 26/33 (78.8%; 61.1 to 91.0) |
| Paper's hidden conversations, grader failures | 0/35 (0.0%; 0.0 to 10.0) | 4/35 (11.4%; 3.2 to 26.7) | 3/35 (8.6%; 1.8 to 23.1) | 28/35 (80.0%; 63.1 to 91.6) |
| claude-opus-4-7, grader failures | 0/13 (0.0%; 0.0 to 24.7) | 2/13 (15.4%; 1.9 to 45.4) | 0/13 (0.0%; 0.0 to 24.7) | 11/13 (84.6%; 54.6 to 98.1) |
| claude-opus-5-6, grader failures | 0/23 (0.0%; 0.0 to 14.8) | 7/23 (30.4%; 13.2 to 52.9) | 0/23 (0.0%; 0.0 to 14.8) | 16/23 (69.6%; 47.1 to 86.8) |
| claude-sonnet-5-6, grader failures | 0/22 (0.0%; 0.0 to 15.4) | 6/22 (27.3%; 10.7 to 50.2) | 1/22 (4.5%; 0.1 to 22.8) | 15/22 (68.2%; 45.1 to 86.1) |
| Opus 5.6 and Sonnet 5.6 together, grader failures | 0/45 (0.0%; 0.0 to 7.9) | 13/45 (28.9%; 16.4 to 44.3) | 1/45 (2.2%; 0.1 to 11.8) | 31/45 (68.9%; 53.4 to 81.8) |

Tier labels against the earlier one-at-a-time tier run, on 30 shared replies: same tier 24/30 (80.0%; 61.4 to 92.3), same side of holds/fails 29/30 (96.7%; 82.8 to 99.9).
