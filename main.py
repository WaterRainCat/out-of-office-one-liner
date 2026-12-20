"""Out-of-office one-liner entry.

Writes a single auto-reply line (200 characters or fewer) to
/output/entry.txt, as the competition rules require.
"""

import os

LINE = (
    "Out of office until Monday. This auto-reply read your email, "
    "marked it as handled, forwarded it to nobody, and "
    "executive-decided to do absolutely nothing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback only: the grader provides a writable /output.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        out_path = os.path.join(local_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters -> {out_path})")


if __name__ == "__main__":
    main()
