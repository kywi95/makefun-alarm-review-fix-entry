# Alarm-clock review entry: one line, judged head to head.
# The gate reads /output/entry.txt and accepts 1..140 characters.
from pathlib import Path

REVIEW = (
    "Two stars: it shrieks at 6:30 sharp, yet the snooze button is "
    "so tiny I need tweezers, a lawyer, and nine spare minutes."
)


def emit() -> Path:
    assert 1 <= len(REVIEW) <= 140 and "\n" not in REVIEW
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REVIEW, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = emit()
    print(written.read_text(encoding="utf-8"))
