"""Small, explicit pattern scrubber; not a complete PII detector."""
import re

PATTERNS = {
    "MYKAD": re.compile(r"(?<!\d)\d{6}[- ]\d{2}[- ]\d{4}(?!\d)"),
    "PHONE": re.compile(r"(?<!\w)(?:\+?60|0)1\d[- ]?\d{3,4}[- ]?\d{4}(?!\d)"),
    "EMAIL": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
}


def redact(text: str) -> tuple[str, list[str]]:
    detected = []
    for kind, pattern in PATTERNS.items():
        text, count = pattern.subn(f"[{kind}_REDACTED]", text)
        if count:
            detected.append(kind)
    # International mobile numbers can also have 12 digits: classify phones first.
    text, compact_count = re.subn(r"(?<!\w)\d{12}(?!\w)", "[MYKAD_REDACTED]", text)
    if compact_count and "MYKAD" not in detected:
        detected.append("MYKAD")
    return text, detected
