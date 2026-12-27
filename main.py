"""Write one polite rule for the shared office microwave to entry.txt.

The sign retires abandoned mystery leftovers with love instead of blame:
warmth first, a concrete Friday deadline, and the punch saved for last.
"""

import os

LINE = "With love: mystery Tupperware beside our shared office microwave, older than our intern, will be respectfully retired Friday — no funeral required."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
