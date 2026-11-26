#!/usr/bin/env python3
"""One-Liner Laughs — one joke, checked, then written to the output.

The entry is a single funny line with a setup and a payoff: the
therapist says embrace your mistakes, so the speaker hugs the
Wi-Fi router, and now the two of them don't speak. A table of tests
guards that line before it reaches /output/entry.txt. The first test
that fails prints its reason to stderr and exits 1, so a bad line
never produces an output file. Deterministic — no network, no
randomness, no clock — so every run writes byte-identical output.
"""

import sys
from pathlib import Path

JOKE = "My therapist told me to embrace my mistakes, so I hugged my Wi-Fi router and now we don't speak."
CHAR_CAP = 200
WORD_MIN = 4
OUTPUT = Path("/output/entry.txt")


def complain(fault):
    print("error: " + fault, file=sys.stderr)
    raise SystemExit(1)


def test_not_blank(line):
    if not line.strip():
        complain("entry is blank")


def test_length(line):
    if len(line) > CHAR_CAP:
        complain("entry is %d chars, over the %d cap" % (len(line), CHAR_CAP))


def test_edges(line):
    if line != line.strip():
        complain("entry has leading or trailing whitespace")


def test_line(line):
    if "\n" in line or "\r" in line:
        complain("entry must be a single line")


def test_spacing(line):
    if "  " in line:
        complain("entry has a double space")


def test_control(line):
    if any(ord(ch) < 32 for ch in line):
        complain("entry has a control character")


def test_letters(line):
    # Pure punctuation or digits are not a joke; the line has to carry
    # at least one real letter before it can make anyone laugh. The
    # search is written out as a plain loop so the rule reads the way
    # it behaves.
    letter_seen = False
    for ch in line:
        if ch.isalpha():
            letter_seen = True
            break
    if not letter_seen:
        complain("entry has no letters")


def test_words(line):
    # Count the whitespace-separated pieces. Four words is the floor:
    # anything shorter is a fragment, not a one-liner.
    chunks = line.split()
    if len(chunks) < WORD_MIN:
        complain("entry has fewer than %d words" % WORD_MIN)


def test_stop(line):
    if not line.endswith("."):
        complain("entry must end with a full stop")


def word_parts(line):
    # One shared split, so every voice test below counts words the
    # same way and a word glued to punctuation never slips through
    # as a false match.
    return line.split()


def test_setup_turn(line):
    # The hinge between setup and payoff is the word "so", padded by
    # spaces on both sides so a word like "also" cannot fake it.
    if " so " not in line:
        complain("entry needs a turn from setup to payoff")


def test_statement(line):
    # A punchline lands; it does not ask. Any question mark turns
    # the joke into a riddle, and riddles are a different entry.
    if "?" in line:
        complain("entry must land as a statement, not a question")


def test_owns_it(line):
    # The joke has to start from the speaker's own life. "My" at the
    # very start is what makes the therapist the speaker's therapist.
    if not line.startswith("My"):
        complain("entry must start from the speaker's own life")


def test_literal_payoff(line):
    # The advice is "embrace", and the joke takes it literally. The
    # word "hugged" is the payoff made physical — without it, the
    # setup has nowhere to go.
    if "hugged" not in word_parts(line):
        complain("entry must take the advice literally")


def test_aftermath(line):
    # A good one-liner shows the fallout, not just the act. "Now" is
    # the word that carries the joke past the hug into the silence
    # that follows it.
    if "now" not in word_parts(line):
        complain("entry must show the fallout")


# The test table, in the order the tests run. Shape tests come
# first: they reject lines that are not even well-formed entries.
# Voice tests follow: they reject lines that are well-formed but
# have no turn, no payoff, or no punchline. Each entry pairs a short
# name with the function that enforces it; the runner below walks
# the list in order and stops at the first failure.
TESTS = [
    # Shape: blank, length, edges, line breaks, spacing, controls.
    ("not-blank", test_not_blank),
    ("length", test_length),
    ("edges", test_edges),
    ("line", test_line),
    ("spacing", test_spacing),
    ("control", test_control),
    # Shape, continued: letters, word count, final full stop.
    ("letters", test_letters),
    ("words", test_words),
    ("stop", test_stop),
    # Voice: setup turn, statement, own life, literal hug, fallout.
    ("setup-turn", test_setup_turn),
    ("statement", test_statement),
    ("owns-it", test_owns_it),
    ("literal-payoff", test_literal_payoff),
    ("aftermath", test_aftermath),
]


def check_everything(line):
    for _name, test in TESTS:
        test(line)


def deliver():
    # Check first, write second: the output file only ever holds a
    # line that passed every test in the table. The report on stdout
    # names the character and word counts so a human can see at a
    # glance that the joke fits its cap.
    check_everything(JOKE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(JOKE, encoding="utf-8")
    size = len(JOKE.split())
    print("wrote %d chars (%d words) to %s" % (len(JOKE), size, OUTPUT))


if __name__ == "__main__":
    deliver()
