#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Santal 33 formula (make.fun 447).

Writes the entry text to /output/entry.txt (program/v1 gate, 1-1000 chars).

Gram check (concentrate):
  Top   0.30 + 0.10                                  = 0.40
  Heart 0.45 + 0.65 + 0.55 + 0.05                    = 1.70
  Base  2.65 + 0.70 + 1.50 + 1.10 + 0.30 + 1.15
        + 0.20 + 0.30                                = 7.90
  Total 0.40 + 1.70 + 7.90                           = 10.00 g
Dilution check: 20% EDP = 10.00 g concentrate + 40.00 g alcohol = 50.00 g.
"""

import os

ENTRY = """Santal 33-Inspired Perfume — 10g concentrate → 50g EDP
Warm creamy sandalwood, dry cedar/papyrus, powdery iris, soft leather smoke.

TOP: Cardamom EO 0.30g; Violet leaf abs. 0.10g
HEART: Orris butter 0.45g; β-Ionone 0.65g; Cypriol EO (papyrus) 0.55g; Birch tar (rectified) 0.05g
BASE: Sandalwood EO 2.65g; Sandalore (or Javanol) 0.70g; Atlas cedar EO 1.50g; Iso E Super 1.10g; Ambroxan 0.30g; Ethylene brassylate (musk) 1.15g; Coumarin 0.20g; Tonka abs. 0.30g
Total: 10.00g
Dilution: 20% EDP = 10g concentrate + 40g perfumer's alcohol (96% ethanol) = 50g (trial: 2g + 8g).

Method: 1) Weigh base → heart → top (0.01g scale) in glass. 2) Cap, swirl, rest 48h. 3) Add alcohol, shake well. 4) Macerate 2–4 weeks cool/dark; shake daily week 1. 5) Coffee-filter if cloudy; bottle, date-label.

Safety: Patch-test inner elbow; wait 24–48h, stop if red/itchy. Avoid eyes/broken skin. Flammable — keep from heat/children; never ingest. Birch tar/coumarin/tonka are potent: follow supplier/IFRA limits.
"""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
