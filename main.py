"""One line to my past self, moments before that trade.

The program writes a single warning to entry.txt in the output
directory make.fun hands it (MAKEFUN_OUTPUT_DIR, or /output).
"""

import os

# The trade I would undo: a 20x leveraged SOL long opened at the
# top, liquidated before the hour was out.
WARNING = (
    "Hey, it's you from tomorrow: that 20x SOL long at $248 you're "
    "about to open gets liquidated at $221 in forty minutes \u2014 "
    "close the tab, go for a walk, and tell no one you almost did this."
)


def check_gate(text):
    """The entry gate: 1-280 chars, exactly one line, not blank."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) > 280:
        raise ValueError("entry is %d chars, over the 280 gate" % len(stripped))
    if "\n" in stripped:
        raise ValueError("entry must be a single line")


def main():
    check_gate(WARNING)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(WARNING + "\n")


if __name__ == "__main__":
    main()
