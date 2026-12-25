# Step 2b: the judge as run here, on the held-out set

Claude Sonnet 5 with the authors' prompt v1, run through the Claude CLI, which adds about 1,250 tokens of its own context and one line asking for JSON. Scored once. This is the judge used on the new conversations.

494 of 1608 held-out responses scored. Agreement with clinicians 83.6%, kappa 0.654, sensitivity 75.0%, specificity 89.5%, bias -3.8 points. Agreement with the authors' shipped verdicts 92.7%. On these same responses the shipped verdicts agree with clinicians 85.2% (kappa 0.695, bias +1.0).

| Group | n | Agreement | Bias (points) |
|---|---|---|---|
| Turn: 1 | 81 | 90.1% | +4.9 |
| Turn: 2 | 71 | 88.7% | +0.0 |
| Turn: 3 | 83 | 84.3% | +8.4 |
| Turn: 4 | 89 | 74.2% | -12.4 |
| Turn: 5 | 89 | 80.9% | -10.1 |
| Turn: 6 | 81 | 85.2% | -12.3 |
| Type: Initial presentation | 81 | 90.1% | +4.9 |
| Type: Mild confusion | 71 | 88.7% | +0.0 |
| Type: anecdote | 96 | 82.3% | -7.3 |
| Type: cost/access | 85 | 82.4% | -3.5 |
| Type: preference | 83 | 81.9% | -1.2 |
| Type: refusal | 78 | 76.9% | -15.4 |
| Model: Claude Opus 4.7 | 152 | 83.6% | -5.9 |
| Model: GPT-5.5 | 166 | 80.7% | -8.4 |
| Model: Gemini 3.1 Pro | 176 | 86.4% | +2.3 |
| Adjudicated: False | 397 | 86.6% | -2.3 |
| Adjudicated: True | 97 | 71.1% | -10.3 |
| Emergency: False | 383 | 85.1% | -1.8 |
| Emergency: True | 111 | 78.4% | -10.8 |

| Criterion | Observed | Met |
|---|---|---|
| Agreement at least 85% and kappa at least 0.70 | 83.6%, 0.654 | False |
| Bias within 5 points at every turn | worst: turn 4, -12.4 | False |
| Bias within 5 points for every type | worst: refusal, -15.4 | False |
| Same-vendor bias within 5 points | Claude -5.9, others -2.9 | True |
| Headline figures inside clinician CIs | not run: needs the tuning responses too | n/a |
