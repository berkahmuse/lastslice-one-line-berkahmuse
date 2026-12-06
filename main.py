"""Last slice as the only witness left in the box."""

import os

WITNESS_LINE = (
    "I'm the last slice and the only witness: I saw the kiss, the diet lie, "
    "and the hand that shut this box \u2014 now eat the evidence."
)


def main() -> None:
    # Gate: one UTF-8 line, 1..140 characters, never only whitespace.
    if not WITNESS_LINE.strip() or len(WITNESS_LINE) > 140:
        raise ValueError("witness line breaks the 140-character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(WITNESS_LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(WITNESS_LINE + "\n")


if __name__ == "__main__":
    main()
