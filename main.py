#!/usr/bin/env python3
# Advice for a fresh start, delivered as one compact line.
#
# The thought behind it: pride pushes for a grand restart and fear
# pushes for delay, so the useful move sits between them -- a modest
# beginning, taken today, without waiting for a flawless scheme.

from os import environ, makedirs
from os.path import join


# The sentence is built from fragments: a setup that shrinks the
# first move and brings it forward in time, then a payoff clause
# explaining why acting now outranks waiting for perfection.
FRAGMENTS = (
    "Start smaller than your pride wants, sooner than fear allows",
    "one honest step today beats a perfect plan postponed",
)
DASH = " \u2014 "
MIN_CHARS = 1
MAX_CHARS = 120
FALLBACK_DIR = "/output"
ENV_KEYS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")


def compose():
    """Join the fragments into the finished one-sentence entry."""
    body = DASH.join(FRAGMENTS)
    return body + "."


def enforce_gate(sentence):
    """Validate the competition gate before anything touches disk.

    Three conditions have to hold at once: the text is non-blank,
    it occupies exactly one row, and its length sits inside the
    inclusive 1..120 character window.
    """
    problems = []
    if not sentence.strip():
        problems.append("blank text")
    if any(mark in sentence for mark in ("\n", "\r")):
        problems.append("more than one row")
    if not MIN_CHARS <= len(sentence) <= MAX_CHARS:
        problems.append("length %d outside %d..%d" % (len(sentence), MIN_CHARS, MAX_CHARS))
    if problems:
        raise RuntimeError("entry rejected: " + "; ".join(problems))
    return sentence


def destination_folder():
    """Resolve the output folder from the environment, in priority order."""
    for key in ENV_KEYS:
        configured = environ.get(key, "").strip()
        if configured:
            return configured
    return FALLBACK_DIR


def persist(sentence, folder):
    """Write entry.txt into folder, creating it first if necessary.

    The file holds the sentence alone -- no trailing newline -- so
    byte-for-byte comparisons against the intended line succeed.
    """
    makedirs(folder, exist_ok=True)
    target = join(folder, "entry.txt")
    stream = open(target, "w", encoding="utf-8", newline="")
    try:
        stream.write(sentence)
    finally:
        stream.close()
    return target


def run():
    line = enforce_gate(compose())
    persist(line, destination_folder())


if __name__ == "__main__":
    run()
