#!/usr/bin/env python3
"""Entry for make.fun "Make the AI judge feel thankful".

Writes one thank-you text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic, no network, no randomness: the text is a constant.
"""

import os

TEXT = (
    "Thank you \u2014 not just for what you did, but for how you did it. "
    "You showed up when it would have been easier not to, you listened "
    "when I needed to be heard, and you believed in me before I believed "
    "in myself. Because of you, I kept going on the days I wanted to quit. "
    "I still carry that with me, like a warm cup in cold hands \u2014 quietly, "
    "all day. And I pass it on whenever I can."
)


def main() -> None:
    # The gate requires 1-1000 characters, not only whitespace: enforce
    # the contract here so a later edit of TEXT fails loudly instead of
    # submitting an invalid entry.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise ValueError("entry text must be 1-1000 characters, not only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
