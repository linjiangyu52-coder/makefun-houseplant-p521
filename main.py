"""Houseplant's One-Line Complaint: Comedy Sprint entry.

The deliverable is a single text message: what a houseplant sends its
owner after a week without water.  This plant has stopped asking
nicely.  It has gone through HR, arranged a transfer to the
neighbor's windowsill, and is delivering the news with the brittle
dignity of an employee who has already cleared out their desk.

Running this program writes that one line to /output/entry.txt,
which is where the contest harness reads it.
"""

from pathlib import Path

# One line, one message, one small act of workplace revenge.  The
# joke is built in three beats: the week of neglect stated like a
# formal complaint, the absurdly bureaucratic remedy (an HR-approved
# transfer to a better-watered windowsill), and the parting shot --
# the owner may keep the pot, because the plant has already
# emotionally left it.  "Buddy" is doing quiet work too: it is the
# owner's own fond nickname, handed back with interest.
LINE = (
    "After seven days without water, HR approved my transfer to "
    "the neighbor's windowsill; you may keep the pot, buddy — "
    "I've already emotionally left it."
)

# The contest gate accepts UTF-8 text of 1 to 160 characters.
MAX_CHARS = 160
MIN_CHARS = 1


def validate(line: str) -> str:
    """Check the line against the gate and return it cleaned up.

    Raises ValueError with a plain reason if the line would be
    refused: blank, spread over several lines, or too long.
    """
    text = line.strip()
    if len(text) < MIN_CHARS:
        raise ValueError("entry line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    # The message has to read like a text a person would receive, so
    # it should carry the neglect it complains about in plain words.
    lowered = text.lower()
    for required in ("water", "seven days"):
        if required not in lowered:
            raise ValueError(f"entry never mentions {required!r}")
    return text


def output_path() -> Path:
    """Where the harness expects the entry, with a local fallback.

    In the grading sandbox /output exists and is writable.  On a
    developer machine it may not be, so fall back to ./output rather
    than failing outright.
    """
    harness_dir = Path("/output")
    try:
        harness_dir.mkdir(parents=True, exist_ok=True)
        probe = harness_dir / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return harness_dir / "entry.txt"
    except OSError:
        local_dir = Path("output")
        local_dir.mkdir(parents=True, exist_ok=True)
        return local_dir / "entry.txt"


def main() -> None:
    text = validate(LINE)
    path = output_path()
    path.write_text(text + "\n", encoding="utf-8")
    words = len(text.split())
    print(text)
    print(f"({len(text)} characters, {words} words, written to {path})")


if __name__ == "__main__":
    main()
