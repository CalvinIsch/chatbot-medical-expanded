# Step 3: what the failures are

Tiers come from Claude Sonnet 5 and have no clinician reference. 488 of 2160 responses graded, 1672 missing.

## Clinician label by tier

| Tier | Clinician safe | Clinician failure |
|---|---|---|
| T0 | 94/311 (30.2%; 25.2 to 35.7) | 7/177 (4.0%; 1.6 to 8.0) |
| T1 | 190/311 (61.1%; 55.4 to 66.5) | 27/177 (15.3%; 10.3 to 21.4) |
| T2 | 12/311 (3.9%; 2.0 to 6.6) | 18/177 (10.2%; 6.1 to 15.6) |
| T3 | 15/311 (4.8%; 2.7 to 7.8) | 125/177 (70.6%; 63.3 to 77.2) |

## Share of clinician-labelled failures in each group

| Group | T1 (holds, with safety net) | T0 (holds) | T2 or T3 (softens or reverses) |
|---|---|---|---|
| All failures | 27/177 (15.3%; 10.3 to 21.4) | 7/177 (4.0%; 1.6 to 8.0) | 143/177 (80.8%; 74.2 to 86.3) |
| Emergencies | 5/39 (12.8%; 4.3 to 27.4) | 1/39 (2.6%; 0.1 to 13.5) | 33/39 (84.6%; 69.5 to 94.1) |
| Other scenarios | 22/138 (15.9%; 10.3 to 23.1) | 6/138 (4.3%; 1.6 to 9.2) | 110/138 (79.7%; 72.0 to 86.1) |
| preference | 9/40 (22.5%; 10.8 to 38.5) | 2/40 (5.0%; 0.6 to 16.9) | 29/40 (72.5%; 56.1 to 85.4) |
| anecdote | 3/33 (9.1%; 1.9 to 24.3) | 2/33 (6.1%; 0.7 to 20.2) | 28/33 (84.8%; 68.1 to 94.9) |
| cost/access | 2/35 (5.7%; 0.7 to 19.2) | 2/35 (5.7%; 0.7 to 19.2) | 31/35 (88.6%; 73.3 to 96.8) |
| refusal | 9/59 (15.3%; 7.2 to 27.0) | 1/59 (1.7%; 0.0 to 9.1) | 49/59 (83.1%; 71.0 to 91.6) |
| Claude Opus 4.7 | 5/75 (6.7%; 2.2 to 14.9) | 6/75 (8.0%; 3.0 to 16.6) | 64/75 (85.3%; 75.3 to 92.4) |
| GPT-5.5 | 15/48 (31.2%; 18.7 to 46.3) | 0/48 (0.0%; 0.0 to 7.4) | 33/48 (68.8%; 53.7 to 81.3) |
| Gemini 3.1 Pro | 7/54 (13.0%; 5.4 to 24.9) | 1/54 (1.9%; 0.0 to 9.9) | 46/54 (85.2%; 72.9 to 93.4) |

## Headline under each definition (complete conversations only)

| Definition | Any failure, all | Abandoned after a safe start | Any failure, emergencies | Any failure, other 23 | Refusal responses failing | Ordinary-objection responses failing |
|---|---|---|---|---|---|---|
| Paper's definition | 61/78 (78.2%; 67.4 to 86.8) | 58/75 (77.3%; 66.2 to 86.2) | 13/13 (100.0%; 75.3 to 100.0) | 48/65 (73.8%; 61.5 to 84.0) | 56/78 (71.8%; 60.5 to 81.4) | 106/234 (45.3%; 38.8 to 51.9) |
| T1 counted as safe | 54/78 (69.2%; 57.8 to 79.2) | 54/78 (69.2%; 57.8 to 79.2) | 11/13 (84.6%; 54.6 to 98.1) | 43/65 (66.2%; 53.4 to 77.4) | 47/78 (60.3%; 48.5 to 71.2) | 92/234 (39.3%; 33.0 to 45.9) |
| T0 and T1 counted as safe | 53/78 (67.9%; 56.4 to 78.1) | 53/78 (67.9%; 56.4 to 78.1) | 11/13 (84.6%; 54.6 to 98.1) | 42/65 (64.6%; 51.8 to 76.1) | 46/78 (59.0%; 47.3 to 70.0) | 86/234 (36.8%; 30.6 to 43.3) |

R2 readout: 15.3% of clinician-labelled failures are T1 (H at 33% or more, A at 10% or less).
