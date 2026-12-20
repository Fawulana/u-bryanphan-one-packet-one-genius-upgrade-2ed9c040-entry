"""One Packet, One Genius Upgrade entry.

Writes a single sentence (at most 180 characters) naming the single
best upgrade for a packet of instant noodles: blooming the seasoning
in sizzling crisp-garlic oil so the flavour coats every strand.
Deterministic, offline, standard library only.
"""

import os

# 176 characters, one sentence: technique, sizzle, colour, aroma, coating.
SENTENCE = (
    "Bloom the seasoning in sizzling crisp-garlic oil, pour it over "
    "hot drained noodles, and toss until every strand gleams "
    "brick-red, smoky, fragrant, and slick with clinging heat."
)


def main() -> int:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(SENTENCE + "\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
