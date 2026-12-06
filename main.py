"""make.fun entry: one line of Python for the Best One Line of Python bounty."""

import os

OUTPUT_NAME = "entry.txt"

ENTRY = (
    "lcp=lambda a:(lambda x,y:next((x[:i] for i,(c,d) in enumerate(zip(x,y)) if c!=d),x))(min(a),max(a))"
)


def main() -> None:
    """Write the one-liner verbatim to entry.txt, no trailing newline."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUTPUT_NAME), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
