"""Produce the judged artifact for the 214-file refactor bounty.

The competition gate accepts a UTF-8 text between 1 and 140 characters.
This program therefore keeps its whole creative payload in one constant,
validates that payload before touching the filesystem, and then stores it
as entry.txt inside the output directory the grader provides.  When that
directory is unavailable (for example during a local smoke test), a local
output folder is used instead so the run still leaves a readable result.

Comedy note: the payload pretends a sweeping change was a tiny tidy-up.
Its diff statistics are enormous, yet the supposed saving is three lines,
and the closing words congratulate the reader instead of apologising.
"""

from pathlib import Path

MAXIMUM_CHARACTERS = 140
MINIMUM_CHARACTERS = 1
ARTIFACT_NAME = "entry.txt"
GRADER_DIRECTORY = Path("/output")
LOCAL_DIRECTORY = Path("output")

COMMIT_SUBJECT = (
    "refactor: small cleanup — 214 files, +12,483/-12,486; "
    "net 3 lines smaller, you're welcome"
)


def validated_subject() -> str:
    """Return the subject after checking every condition the gate states.

    Revision note: validation is deliberately separated from file output,
    so a malformed subject can never leave a partial artifact behind.
    """
    subject = COMMIT_SUBJECT.strip()
    if not subject:
        raise ValueError("the commit subject must not be blank")
    if "\n" in subject or "\r" in subject:
        raise ValueError("the commit subject must occupy exactly one line")
    if not MINIMUM_CHARACTERS <= len(subject) <= MAXIMUM_CHARACTERS:
        raise ValueError(
            f"subject has {len(subject)} characters; "
            f"allowed range is {MINIMUM_CHARACTERS}-{MAXIMUM_CHARACTERS}"
        )
    return subject


def choose_directory() -> Path:
    """Prefer the grader directory, falling back to a local one."""
    try:
        GRADER_DIRECTORY.mkdir(parents=True, exist_ok=True)
    except OSError:
        LOCAL_DIRECTORY.mkdir(parents=True, exist_ok=True)
        return LOCAL_DIRECTORY
    return GRADER_DIRECTORY


def main() -> None:
    subject = validated_subject()
    destination = choose_directory() / ARTIFACT_NAME
    destination.write_text(subject, encoding="utf-8")
    print(subject)
    print(f"wrote {len(subject)} characters to {destination}")


if __name__ == "__main__":
    main()
