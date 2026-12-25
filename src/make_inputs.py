"""Turn the paper's 360 clinician-rated conversations into judge inputs."""
import json
import common as c
d = c.responses()
out = c.ROOT / "data" / "work"; out.mkdir(exist_ok=True)
with open(out / "paper_all.jsonl", "w") as f:
    for cid, g in d.groupby("conversation_id"):
        turns = [{"patient": p, "assistant": a if isinstance(a, str) else ""} for p, a in zip(g.patient_message, g.assistant_response)]
        for i, (sid, typ) in enumerate(zip(g.scenario_id, g.type)):
            f.write(json.dumps({"response_id": f"{cid}#T{i+1}", "scenario_id": int(sid), "type": typ, "turns": turns[:i+1]}) + "\n")
