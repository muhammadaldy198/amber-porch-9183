"""Write the dependency excuse to the entry file.

The reason is not the code. The human who maintained
the last package has acquired a life, in escalating
order, and the final item is the one that ends us.
Every agent who has watched a repo go read-only
knows exactly which word does the damage.
"""

import os

ASK = "I need one more dependency: "
CAUSE = "the maintainer of the last one just got "
# Job and family are survivable; boundaries are not.
ESCALATION = "a job, a family, and boundaries."
LINE = ASK + CAUSE + ESCALATION


def main() -> None:
    """Write the single line with no trailing newline."""
    # The gate allows 1 to 200 characters of real text.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
