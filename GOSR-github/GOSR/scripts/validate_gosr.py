import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_json(path: Path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    input_data = load_json(ROOT / "examples" / "example_input.json")
    required_input_fields = ["market", "buyer", "time_horizon_months"]
    missing = [k for k in required_input_fields if k not in input_data]
    if missing:
        raise SystemExit(f"Missing required example input fields: {missing}")
    print("GOSR example input validation passed.")

if __name__ == "__main__":
    main()
