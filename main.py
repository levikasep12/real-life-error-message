"""Entry for "Funniest Error Message for Real Life Wins".

Writes one single-sentence error message to /output/entry.txt,
complete with a realistic error code. The gate allows 1 to 180
UTF-8 characters and the brief caps the sentence at 25 words.
"""

from pathlib import Path

ENTRY = (
    "ERR_ADULT_503: Responsibility service unavailable — your "
    "laundry has been pending since Tuesday, and the system "
    "refuses to pretend otherwise."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
