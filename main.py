import os
from pathlib import Path

# Result first, team second, pain removed last -- that ordering is the hook.
FORMULA = "{specific_result} for {their_team} without {painful_thing}?"
EXAMPLE = dict(specific_result="3 fewer no-shows a week", their_team="your clinic's front desk", painful_thing="new software")

def render(template, values):
    filled = template.format(**values)
    text = f"Formula: {template} Example: {filled}"
    assert "\n" not in text
    return text

if __name__ == "__main__":
    text = render(FORMULA, EXAMPLE)
    target = Path("/output/entry.txt") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
