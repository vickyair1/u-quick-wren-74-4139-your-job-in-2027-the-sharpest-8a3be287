"""One-line forecast for "Your Job in 2027: The Sharpest Line".

Writes a single sentence: a prediction about what AI does to one specific
job by 2027. The line pins the twist to a radiologist's signature hedge,
the phrase dictated at the end of a report when the reader will not fully
commit to the read, and lands on the human keeping authorship of verdicts
the model made.
"""

import os

ENTRY_TEXT = (
    "By 2027 AI reads every scan, so radiologists just add "
    "'clinical correlation recommended' to verdicts they never made."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
