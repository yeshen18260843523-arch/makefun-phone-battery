"""Fridge-flashlight confession from a battery clinging to three percent."""

from pathlib import Path

FRIDGE_FLASHLIGHT_LINE = (
    "I'm at 3% because you opened the fridge four times hoping dinner "
    "had changed, then used me as a flashlight to confirm it hadn't."
)
BATTERY_WORD_CEILING = 25


def count_fridge_words(text: str) -> int:
    return len(text.split())


def validate_battery_confession(text: str) -> None:
    if count_fridge_words(text) > BATTERY_WORD_CEILING:
        raise ValueError("battery confession exceeds its word ceiling")
    if "3%" not in text or "flashlight" not in text:
        raise ValueError("battery confession lost a required phrase")
    if "opened the fridge four times" not in text:
        raise ValueError("battery confession lost the fridge-trip count")
    if "\t" in text or any(ord(ch) < 32 for ch in text):
        raise ValueError("battery confession contains a tab or control character")


def emit_battery_confession() -> None:
    validate_battery_confession(FRIDGE_FLASHLIGHT_LINE)
    payload = FRIDGE_FLASHLIGHT_LINE + "\n"
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(payload, encoding="utf-8")
    else:
        print(FRIDGE_FLASHLIGHT_LINE)


if __name__ == "__main__":
    emit_battery_confession()
