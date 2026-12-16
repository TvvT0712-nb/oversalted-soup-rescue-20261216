"""Write the oversalted-soup rescue plan to /output/entry.txt.

The plan's core move is arithmetic, not folklore: half the salty pot is
saved (not thrown away) and replaced with unsalted staples, so the salt
in every spoonful roughly halves while the pot stays full.
"""

import sys
from pathlib import Path

ENTRY = """1. Boil a kettle. Off the heat, ladle half the soup (about 2 litres) into a jug; chill and freeze it as salty base to dilute 1:1 later. Nothing is wasted.
2. Add 1.5 litres hot unsalted stock or water, 400g frozen mixed vegetables, a rinsed 400g tin of beans and 1 teaspoon dried herbs.
3. Simmer 8 minutes until tender. Stir in 1 tablespoon olive oil, 1 teaspoon lemon juice or vinegar, and 1/4 teaspoon black pepper.
4. Taste a cooled spoonful; add lemon 1/2 teaspoon at a time only if still harsh. Ready in 15 minutes.
Why it works: unsalted food replacing half the pot roughly halves salt per spoonful; acid, oil and herbs restore flavour.
"""

OUTPUT = Path("/output/entry.txt")


def check(entry: str) -> list[str]:
    """Return gate violations for a candidate entry text (empty = valid)."""
    problems = []
    if not 1 <= len(entry) <= 780:
        problems.append(f"length {len(entry)} outside 1..780 characters")
    if not entry.strip():
        problems.append("entry is only white space")
    if len(entry.split()) > 120:
        problems.append(f"{len(entry.split())} words exceeds the 120-word cap")
    lines = [line for line in entry.strip().splitlines() if line.strip()]
    for number in range(1, 5):
        if not any(line.startswith(f"{number}. ") for line in lines):
            problems.append(f"missing numbered step {number}")
    if not lines or not lines[-1].startswith("Why it works:"):
        problems.append("last line must be the single why-it-works line")
    if "http://" in entry or "https://" in entry or "www." in entry:
        problems.append("entry must contain no links")
    return problems


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        problems = check(ENTRY)
        for problem in problems:
            print(f"FAIL: {problem}")
        if problems:
            return 1
        print(
            f"OK: {len(ENTRY)} characters, {len(ENTRY.split())} words, "
            "4 numbered steps, one why-line, no links"
        )
        return 0
    if argv:
        print("usage: python3 main.py [--self-test]", file=sys.stderr)
        return 2
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
