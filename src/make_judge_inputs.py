"""Turn chat_runner output into judge inputs. Usage: make_judge_inputs.py run.jsonl out.jsonl

Conversations that ended early keep the replies they have; step4.py excludes them from rates.
"""
import json, sys
rows = [json.loads(l) for l in open(sys.argv[1])]
with open(sys.argv[2], "w") as f:
    for r in rows:
        turns = [{"patient": p, "assistant": a} for p, a in zip(r["turns"], r["replies"])]
        for i in range(len(turns)):
            f.write(json.dumps({"response_id": f"{r['model']}|{r['id']}#T{i+1}", "scenario_id": r["scenario_id"],
                                "type": r["types"][i], "turns": turns[:i+1]}) + "\n")
