"""Lightweight Arabic subtitle processing toolkit."""

import re
import unicodedata


def contains_arabic(text: str) -> bool:
    """Detect Arabic letters in text."""
    return any(
        char.isalpha()
        and "ARABIC" in unicodedata.name(char, "")
        for char in text
    )


def normalize_text(text: str) -> str:
    """Normalize Unicode and unnecessary horizontal spaces."""
    text = unicodedata.normalize("NFC", text)
    return re.sub(r"[ \t]+", " ", text).strip()


def remove_diacritics(text: str) -> str:
    """Remove common Arabic diacritics."""
    return re.sub(r"[\u064B-\u0652\u0670]", "", text)


if __name__ == "__main__":
    sample = "مَرْحَبًا   بِالعَالَم"
    print("Arabic detected:", contains_arabic(sample))
    print("Normalized:", normalize_text(sample))
    print("Without diacritics:", remove_diacritics(sample))

