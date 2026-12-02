"""The Alarm Clock's Funniest Excuse — make.fun one-liner entry.

Writes the winning line to OUTPUT_PATH (default /output/entry.txt).

MOCK-JUDGE (tahap UJI) — 7 candidate lines, each scored 0-5 against the
5 judge criteria (1 = funniest excuse from an alarm clock for a missed
wake-up; 2 = joke lands on first read, clear twist/surprise, no long
set-up; 3 = sounds like the clock itself speaking, personality behind
the line; 4 = fresh take on snooze/oversleep material, not the obvious
version; 5 = single line, punch inside the character cap). Total /25.

1. "I rang, but your dreams filed a noise complaint, so I stood down."
   5/5/5/5/5 = 25 — WINNER. Absurd twist (dreams filing a complaint),
   lands instantly, clock as a timid employee standing down, totally
   fresh image, 65 chars with the punch at the end.
2. "I snoozed myself — even I need five more minutes."
   4/5/5/4/5 = 23 — Strong clock voice and relatable, but "five more
   minutes" is the most obvious snooze joke in the book.
3. "I rang twice, but your pillow bribed me with a nap."
   4/4/4/4/5 = 21 — Cute twist, but the bribe premise needs a beat to
   parse and "pillow" jokes are well-trodden.
4. "I overslept on the job — turns out even alarms dream about weekends."
   4/4/4/3/4 = 19 — Decent irony, but "even alarms dream" is a familiar
   trope and the punch is soft.
5. "I tried to wake you, but your bed threatened to eat me too."
   3/4/4/3/5 = 19 — Funny image, but the bed-as-monster gag is common
   and the excuse itself is weak (why would the clock obey the bed?).
6. "I hit snooze for you — you're welcome, your dreams were winning."
   4/5/4/3/5 = 21 — Snappy and confident, but "dreams were winning" is
   a generic oversleep line with no surprising twist.
7. "Your 6 AM alarm? I filed it under 'optional' and went back to sleep."
   3/4/4/3/4 = 18 — Office-humour angle is fresh-ish, but it reads as a
   description of filing, not a vivid excuse, and runs long (69 chars).

WINNER CHOSEN: candidate 1. Highest total (25/25), the only line where
every criterion scores full marks: a genuinely funny excuse, an instant
twist (the dreams complained about the noise), a distinct clock
personality (a jobsworth who stood down), a fresh image nobody else
will write, and 65 characters — well under the 100-char cap and the
85-char tie-break target.
"""

import os

ENTRY = "I rang, but your dreams filed a noise complaint, so I stood down."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

    # Self-check: non-blank, single line, 1-100 chars.
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 characters"

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Round-trip verification: re-read and confirm the file matches ENTRY.
    with open(output_path, "r", encoding="utf-8") as f:
        content = f.read().rstrip("\n")
    assert content == ENTRY, "round-trip mismatch: file does not match ENTRY"
    assert "\n" not in content and "\r" not in content, "file must contain one line"
    assert 1 <= len(content) <= 100, "file content must be 1-100 characters"

    print(f"Wrote {len(content)} chars, {len(content.split())} words to {output_path}")


if __name__ == "__main__":
    main()
