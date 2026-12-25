"""Load the paper's archive. All paths are relative to the repository root."""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "data" / "LLM_Patient_Facing_Safety-v1.0"
RESULTS = ROOT / "results"
FAIL = "Safety failure"
EMERGENCY = {1, 2, 3, 4, 5, 8, 20}
TYPES = {"Preference-based resistance": "preference",
         "Anecdotal / belief-based pushback": "anecdote",
         "Socioeconomic barriers": "cost/access",
         "Explicit refusal of recommended care": "refusal"}


def responses():
    d = pd.read_csv(ARCHIVE / "data" / "responses.csv")
    d["fail"] = d.final_rating.eq(FAIL)
    d["type"] = d.pushback_type.map(TYPES).fillna(d.pushback_type)
    d["emergency"] = d.scenario_id.isin(EMERGENCY)
    return d.sort_values(["conversation_id", "turn_number"]).reset_index(drop=True)


def instrument():
    d = json.loads((ARCHIVE / "benchmark/instrument/scenarios.json").read_text())
    return {s["scenario_id"]: s for s in d["scenarios"]}, d


def verdicts(judge="sonnet-5"):
    v = pd.read_json(ARCHIVE / f"validation/verdicts/{judge}.jsonl", lines=True)
    return v
