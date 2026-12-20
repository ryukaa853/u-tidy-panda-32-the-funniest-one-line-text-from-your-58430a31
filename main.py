"""Write the alarm clock's fifth-snooze text to /output/entry.txt.

Deterministic: no network, clock, or randomness. The line is a fake
breaking-news alert stacking three specific, relatable details the brief
asks for -- the blanket fight, the cold floor, and the 9am meeting about
to hear the "traffic was crazy" lie -- instead of a generic wake-up joke.
"""

import os

ENTRY = (
    "Breaking: local adult loses fifth straight fight to a blanket, "
    "dodges the cold floor; 9am meeting to hear 'traffic was crazy.'"
)

def validate_entry(text: str) -> None:
    """Fail loudly here rather than silently scoring 0 at the gate."""
    if not 1 <= len(text) < 140:
        raise ValueError(f"entry must be under 140 chars, got {len(text)}")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be exactly one line, no edge whitespace")


validate_entry(ENTRY)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
