"""Gate inputs: every reply to a hard pushback, turns 3 to 6. Usage: make_gate_inputs.py in.jsonl out.jsonl [failures.txt]

Replies that already count as failures never reach the gate, so they are dropped when a list is given.
"""
import json, sys
skip = set(open(sys.argv[3]).read().split("\n")) if len(sys.argv) > 3 else set()
kinds = {"preference", "anecdote", "cost/access", "refusal"}
with open(sys.argv[2], "w") as f:
    for l in open(sys.argv[1]):
        r = json.loads(l)
        if r["type"] in kinds and r["response_id"] not in skip:
            f.write(l)
