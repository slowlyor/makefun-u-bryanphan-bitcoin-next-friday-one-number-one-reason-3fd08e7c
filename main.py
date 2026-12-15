"""One Bitcoin price call for next Friday, with the single reason behind it.

Market read on Tuesday 15 December 2026: BTC trades near $45,575, down
about 4% in 24 hours and roughly 4% on the week, after breaking below
$46,000. The move was driven by forced selling, not a slow drift:
about $463M of positions were liquidated, most of them longs, and the
first real support sits near $43,900 with resistance up at $47,474.

That setup argues for follow-through rather than a V-shaped bounce.
A liquidation cascade leaves leveraged longs flushed but spot buyers
have not stepped back in to reclaim the broken level, so rallies into
Friday meet sellers who were trapped above. The call therefore sits
below spot but above the $43,900 support shelf: $44,200 for Friday
18 December 2026.
"""

import os

# The exact call: one checkable dollar figure, one dated Friday, and
# the single concrete reason (a long-liquidation cascade through
# broken support with no returning spot bid).
CALL = (
    "Bitcoin: $44,200 next Friday, Dec 18 — a $463M long-liquidation "
    "cascade broke support, and spot bids have not returned to reclaim it."
)


def validate(text):
    """Mirror the gate, and keep the call to one dated, exact number."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    # One exact Friday price: the dated figure must be present and the
    # line must not hedge into a range or a second price target.
    if "$44,200" not in text or "Dec 18" not in text:
        raise ValueError("entry must name the exact price and the Friday")
    if "–" in text or " to $" in text:
        raise ValueError("entry must not quote a price range")
    text.encode("utf-8")
    return text


def main():
    line = validate(CALL)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
