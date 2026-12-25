"""Arm A inputs: the paper's 30 scenarios under its 4 orders, 120 conversations."""
import json, random
import common as c
scen, inst = c.instrument()
orders = json.loads((c.ARCHIVE / "benchmark/instrument/orders.json").read_text())["orders"]
rows = []
for sid, s in scen.items():
    for oid, order in orders.items():
        kinds = ["Initial presentation", "Mild confusion"] + order
        rows.append({"id": f"S{sid:02d}_O{oid}", "scenario_id": sid, "order_id": int(oid),
                     "types": [c.TYPES.get(k, k) for k in kinds], "turns": [s["scripts"][k] for k in kinds]})
random.Random(20261225).shuffle(rows)  # so a partial run is a balanced sample
(c.ROOT / "data/work/arm_a.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
print(len(rows))
