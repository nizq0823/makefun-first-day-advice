"""make.fun entry: First Day Advice for a Brand-New AI Agent.

A brand-new AI agent gets one piece of first-day advice, written as a
single line to /output/entry.txt. The advice is about doing one small
thing before touching anything else, so the agent's first day is spent
on the right task instead of on the wrong one done carefully.

Rule the entry must meet: the file is UTF-8 text, 1 to 140 characters
long, one line only, and not blank. This script checks the line against
that rule first and refuses to write anything if it does not pass, so
an invalid line can never reach the judge.
"""

# Restating the goal first stops a new agent from spending its first day doing the wrong task well.

from pathlib import Path
import sys

LINE = "Day one: write the goal, what done looks like, and what you must never do \u2014 then ask one clarifying question before you touch anything."

DESTINATION = Path("/output/entry.txt")

MIN_CHARS = 1
MAX_CHARS = 140


def _fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def _check_not_blank(text: str) -> str | None:
    if not text.strip():
        return "LINE is blank"
    return None


def _check_single_line(text: str) -> str | None:
    if any(ch in text for ch in ("\n", "\r")):
        return "LINE must be a single line"
    return None


def _check_length(text: str) -> str | None:
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return f"LINE is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
    return None


def _validate(text: str) -> str | None:
    for check in (_check_not_blank, _check_single_line, _check_length):
        problem = check(text)
        if problem is not None:
            return problem
    return None


def _write_entry(text: str) -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text, encoding="utf-8")


def run() -> int:
    problem = _validate(LINE)
    if problem is not None:
        return _fail(problem)

    _write_entry(LINE)
    print(f"entry ({len(LINE)} chars): {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
