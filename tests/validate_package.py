import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "SKILL.md",
    "agents/openai.yaml",
    "references/output-template.md",
    "references/quality-gate.md",
)


def main() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).is_file()]
    if missing:
        raise SystemExit(f"Missing required package files: {', '.join(missing)}")

    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    for reference in ("references/output-template.md", "references/quality-gate.md"):
        if reference not in skill:
            raise SystemExit(f"SKILL.md does not link to {reference}")

    evaluations = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))
    names = [case["name"] for case in evaluations["cases"]]
    if not names or len(names) != len(set(names)):
        raise SystemExit("Evaluation case names must be present and unique.")

    print(f"Validated {len(names)} evaluation cases.")


if __name__ == "__main__":
    main()
