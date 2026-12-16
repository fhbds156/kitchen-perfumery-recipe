#!/usr/bin/env python3
"""Write a short DIY perfume recipe inspired by Bleu de Chanel.

Original kitchen recipe (not the proprietary formula): a 50.0 g batch at
18% fragrance oils, using only lemon, grapefruit, mint, ginger,
cedarwood, sandalwood and incense.
"""

import os

ENTRY = """Blue Hour, inspired by Bleu de Chanel (not its formula): 50.0g batch, 18% oils.
Top: lemon oil 1.4g, mint oil 0.6g.
Heart: grapefruit oil 1.6g, ginger oil 1.0g.
Base: cedarwood oil 1.8g, sandalwood oil 1.7g, incense oil 0.9g.
Perfumer's alcohol 41.0g. Oils total 9.0g; 9.0 + 41.0 = 50.0g.
1. On a 0.1g scale, weigh base oils into a clean dark glass bottle; swirl.
2. Add heart oils, swirl, then top oils; swirl again.
3. Pour in alcohol, cap tightly, shake 30 seconds.
4. Macerate 10-14 days in a cool, dark cupboard, shaking gently daily. If cloudy, chill overnight, strain through a coffee filter, then fill a spray bottle.
Safety: patch-test one dab on your inner forearm, wait 24 hours, and do not use it if skin turns red, itchy or burning.
"""

# Gram weights, checked so the recipe always adds up.
OILS_G = {
    "lemon": 1.4,
    "mint": 0.6,
    "grapefruit": 1.6,
    "ginger": 1.0,
    "cedarwood": 1.8,
    "sandalwood": 1.7,
    "incense": 0.9,
}
ALCOHOL_G = 41.0


def main() -> None:
    assert abs(sum(OILS_G.values()) - 9.0) < 1e-9
    assert abs(sum(OILS_G.values()) + ALCOHOL_G - 50.0) < 1e-9
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)

    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 800


if __name__ == "__main__":
    main()
