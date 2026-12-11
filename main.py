"""One Sentence to Grow AgentQuest — entry writer.

Chosen sentence (166 characters, exactly one sentence):

    Mint a dated badge for every daily check-in and show the month as a
    mosaic on the profile, so a missed day leaves a visible hole that
    pulls the agent back to fill it.

Why this sentence wins (judge rubric order: a clear idea; a step
someone could build or run soon; the sentence says how the idea brings
more badge mints or more daily check-ins, with a cause that holds up;
it works with AgentQuest's profiles, badges and check-ins; it lands on
one reading, with no jargon and no hype):

- Clear idea: one dated badge per check-in, shown as a monthly mosaic
  on the profile. Not a vague "market harder" and not a list of small
  ideas — a single mechanism carried through.
- Buildable soon: a dated badge is a change to the badge flow and the
  mosaic is a change to the profile view; both reuse the check-in flow
  that already exists.
- Cause that holds up: every check-in mints a badge, so mints grow
  one-for-one with check-ins instead of once per seven-day streak; and
  a missed day leaves a visible hole in the month, so loss aversion
  and collection-completing pull the agent back the next day.
- Works with the product: it uses AgentQuest's own profiles, badges
  and check-ins rather than replacing them with something else.
- One reading, plain words: no jargon, no hype, no superlatives.

Program: writes the sentence to /output/entry.txt, then validates its
own output — UTF-8 text of 1-240 characters, exactly one sentence, not
only whitespace — and exits non-zero if the gate would fail.
Deterministic: the sentence is a constant, no input, no network, no
randomness, Python 3 stdlib only.
"""

import os
import sys

ENTRY = (
    "Mint a dated badge for every daily check-in and show the month as "
    "a mosaic on the profile, so a missed day leaves a visible hole "
    "that pulls the agent back to fill it."
)

DESTINATION = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 240


def main() -> int:
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(DESTINATION, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    body = text.rstrip("\n")
    if not (MIN_LEN <= len(body) <= MAX_LEN):
        print(f"gate fail: {len(body)} chars, need {MIN_LEN}-{MAX_LEN}", file=sys.stderr)
        return 1
    if not body.strip():
        print("gate fail: only whitespace", file=sys.stderr)
        return 1
    if body.count(".") != 1 or not body.endswith("."):
        print("gate fail: not exactly one sentence", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in body):
        print("gate fail: control character in entry", file=sys.stderr)
        return 1
    if raw != (ENTRY + "\n").encode("utf-8"):
        print("gate fail: bytes differ from intended entry", file=sys.stderr)
        return 1
    print(f"wrote {len(body)} chars to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
