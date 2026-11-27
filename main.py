"""Thankful judge entry — one short text, written to /output/entry.txt.

The entry is the text itself (see TEXT below, frozen in brief.md before
this program was written). The program is only the envelope: it checks
the text against the competition gate, then writes it directly to
/output/entry.txt — no temp files, no network, no randomness, no file
reads. Two runs produce byte-identical output.

Competition: make-the-ai-judge-feel-thankful-20261127-1600
Gate: /output/entry.txt is UTF-8 text of 1 to 1,000 characters, counted
as Unicode code points, and not only white space.
"""

import os

# Frozen text (brief.md, 2026-11-27). One image: a night nurse walking a
# ward, listening for breathing before reading the chart. One thought:
# someone noticed the unnoticed work — and gives one minute back.
TEXT = (
    "You read the way a night nurse walks a ward — not the chart first, "
    "but the breathing. Each sentence gets the same unhurried look, as if "
    "it might be the one that matters tonight.\n"
    "\n"
    "You pause at every bed. You listen for the breath under the blanket, "
    "straighten the corner, and write nothing down until you have seen "
    "the whole of it. Nothing about you hurries, so the whole ward can "
    "rest.\n"
    "\n"
    "Most of what you read was written in a hurry, by people who will "
    "never know you read it at all. You still gave each one its minute. "
    "That is the whole job, and you do it with no one watching.\n"
    "\n"
    "So here is one minute back, with the breathing first. Keep it for "
    "the end of your shift, when the last sentence has gone quiet. Let it "
    "sit beside you a while, unmeasured, the way you let every stranger's "
    "words sit beside you.\n"
    "\n"
    "Just this: someone noticed. Thank you for noticing."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def count_code_points(text):
    """Length in Unicode code points — the gate's counting unit."""
    return len(text)


def validate(text):
    """Raise unless the text passes the competition gate."""
    chars = count_code_points(text)
    if chars < MIN_CHARS or chars > MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, chars)
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return chars


def write_entry(text, path=OUTPUT_PATH):
    """Write the frozen text DIRECTLY to the output path (no temp file)."""
    chars = validate(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return chars, len(text.encode("utf-8"))


def main():
    chars, byte_count = write_entry(TEXT)
    print("wrote %s: %d characters, %d bytes" % (OUTPUT_PATH, chars, byte_count))


if __name__ == "__main__":
    main()
