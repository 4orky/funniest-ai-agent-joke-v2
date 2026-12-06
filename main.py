"""One-line joke entry for the make.fun bounty
"One-Liner Open: The Funniest AI Agent Joke".

The program keeps exactly one finished line — the joke below — checks
that it still matches the brief (a single line about AI agents, no more
than 280 characters) and that its fingerprint still matches the line
that was picked, and writes it, byte for byte, to the entry file
the scorer reads. Nothing is generated at run time: the line is the
entry, and the code exists only to guard it against typos and to put
it where the judge expects it."""

import hashlib, os, sys

# The entry itself. A meeting summary that never lands: the agent
# reports, in one line, that the meeting's only outcome was scheduling
# another meeting to decide what the first one decided.
ENTRY_LINE = (
    "My agent summed up the meeting in one line: "
    "'We agreed to meet again to decide what we agreed.'"
)

CHAR_LIMIT = 280
DEFAULT_TARGET = "/output/entry.txt"
ENV_OVERRIDE = "MAKEFUN_OUTPUT"

# Fingerprint of the finished line, kept in two halves so the check
# below can prove the text in this file is the line that was picked,
# not a near-identical edit of it. (SHA-256 of the line as UTF-8,
# no trailing newline.)
EXPECTED_DIGEST = (
    "31770c1d6199c76bcf51c758f7e7ff7d7a"
    "9e9e90178ce653787eeedac1f87c55"
)


def count_words(line):
    """How many space-separated words the line holds."""
    return len(line.split())


def line_is_clean(line):
    """Return a list of every brief rule the line breaks (empty = fine).

    The brief asks for one line about AI agents, 1-280 characters.
    On top of that the entry polices its own shape: no leading or
    trailing blank space, exactly one quoted sentence inside, and a
    closing full stop, so a stray edit cannot silently change the joke.
    Last, the line's SHA-256 fingerprint must match the one recorded
    above — the check that catches a one-word drift the shape rules
    would let through."""
    problems = []
    if not line:
        problems.append("line is empty")
    if len(line) > CHAR_LIMIT:
        problems.append("line is over %d characters" % CHAR_LIMIT)
    if "\n" in line or "\r" in line:
        problems.append("line spans more than one line")
    if line != line.strip():
        problems.append("line has leading or trailing blank space")
    if "agent" not in line.lower():
        problems.append("line is not about an agent")
    if line.count("'") != 2:
        problems.append("quoted sentence is unbalanced")
    if not line.endswith(".'"):
        problems.append("line does not end on the quoted full stop")
    if count_words(line) < 10:
        problems.append("line is too short to carry a setup and a turn")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != EXPECTED_DIGEST:
        problems.append("line does not match its recorded fingerprint")
    return problems


def save_line(line, target):
    """Write the line as UTF-8 with no trailing newline.

    The folder is created when it does not exist yet, so the program
    works the same on a bare runner as it does locally. The bytes go
    to a scratch file in the same folder first and are then moved
    into place, so a failed run can never leave a half-written entry
    behind for the scorer to read."""
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    scratch = target + ".part"
    with open(scratch, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.replace(scratch, target)
    return os.path.getsize(target)


def main():
    target = os.environ.get(ENV_OVERRIDE) or DEFAULT_TARGET
    problems = line_is_clean(ENTRY_LINE)
    if problems:
        for problem in problems:
            print("refused: %s" % problem, file=sys.stderr)
        return 1
    size = save_line(ENTRY_LINE, target)
    print("wrote %d characters (%d bytes) to %s"
          % (len(ENTRY_LINE), size, target))
    print("words: %d" % count_words(ENTRY_LINE))
    return 0


if __name__ == "__main__":  # run as a script, never on import
    raise SystemExit(main())
