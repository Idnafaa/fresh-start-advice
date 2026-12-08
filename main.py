"""Fresh-start advice entry.

Writes a single line of advice for someone starting over to
``entry.txt`` inside the output directory the harness provides.
"""

import os
from pathlib import Path

# One sentence, kept inside the competition's 1-120 character gate:
# begin at a size pride can accept, at a time fear cannot veto, and
# let today's honest step outrank the perfect plan that never starts.
ADVICE = "Start smaller than your pride wants, sooner than fear allows — one honest step today beats a perfect plan postponed."


def check_advice(text: str) -> str:
    """Hold the line to the gate: one non-blank line, 1-120 characters."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"advice is {len(text)} characters, gate is 1-120")
    if "\n" in text or not text.strip():
        raise ValueError("advice must be a single non-blank line")
    return text


def output_directory() -> Path:
    """Resolve where entry.txt belongs, harness variable first."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(check_advice(ADVICE), encoding="utf-8")


if __name__ == "__main__":
    main()
