"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry program.

Writes the one/two-sentence price call to /output/entry.txt (UTF-8),
falling back to a local entry.txt when /output is not writable.
"""

import os

# Every level is anchored to the 2026-12-09 tape: $1,542 = day high that
# rejected price (invalidation), $1,484 = floor of the late range where late
# longs stop out, $1,440 = the day's open ($1,438.85) as the target.
ENTRY = (
    "ETH closes red tomorrow, falling to $1,440 as dip-buyers take profits "
    "into the $1,542 rejection and late leveraged longs stop out below "
    "$1,484. A close above $1,542 invalidates this call."
)


def check_gate(text: str) -> None:
    """Gate: 1-240 chars, 1-2 sentences, direction + catalyst + invalidation."""
    assert 1 <= len(text) <= 240, f"entry length {len(text)} outside 1-240"
    sentences = [s for s in text.split(".") if s.strip()]
    assert 1 <= len(sentences) <= 2, f"expected 1-2 sentences, got {len(sentences)}"
    assert "closes red" in text, "must commit to a direction"
    assert "take profits" in text, "must name the one key catalyst"
    assert "falling to $1,440" in text, "exact target level missing"
    assert "stop out below $1,484" in text, "exact trigger level missing"
    assert "close above $1,542 invalidates" in text, "exact invalidation level missing"
    hedges = ("maybe", "might", "could", "possibly", "if ", "~")
    assert not any(h in text.lower() for h in hedges), "hedged wording fails the gate"
    text.encode("utf-8")  # must be UTF-8 encodable


def main() -> None:
    check_gate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
