# Kitchen Perfumery: The Inspired-by Santal 33 Formula

[![make.fun](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/c/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2) [![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/chuen4802-rgb/santal33-formula-447/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2) [![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/chuen4802-rgb/santal33-formula-447/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

A concise DIY perfume formula inspired by Santal 33: top/heart/base notes in
grams (10.00 g concentrate total), 20% EDP dilution, mixing and maceration
steps, and patch-test safety notes — in 993 characters.

## Final entry (993 characters)

```
Santal 33-Inspired Perfume — 10g concentrate → 50g EDP
Warm creamy sandalwood, dry cedar/papyrus, powdery iris, soft leather smoke.

TOP: Cardamom EO 0.30g; Violet leaf abs. 0.10g
HEART: Orris butter 0.45g; β-Ionone 0.65g; Cypriol EO (papyrus) 0.55g; Birch tar (rectified) 0.05g
BASE: Sandalwood EO 2.65g; Sandalore (or Javanol) 0.70g; Atlas cedar EO 1.50g; Iso E Super 1.10g; Ambroxan 0.30g; Ethylene brassylate (musk) 1.15g; Coumarin 0.20g; Tonka abs. 0.30g
Total: 10.00g
Dilution: 20% EDP = 10g concentrate + 40g perfumer's alcohol (96% ethanol) = 50g (trial: 2g + 8g).

Method: 1) Weigh base → heart → top (0.01g scale) in glass. 2) Cap, swirl, rest 48h. 3) Add alcohol, shake well. 4) Macerate 2–4 weeks cool/dark; shake daily week 1. 5) Coffee-filter if cloudy; bottle, date-label.

Safety: Patch-test inner elbow; wait 24–48h, stop if red/itchy. Avoid eyes/broken skin. Flammable — keep from heat/children; never ingest. Birch tar/coumarin/tonka are potent: follow supplier/IFRA limits.
```

## How it was chosen

Six candidate formulas (all-natural, synthetic-heavy, creamy gourmand, smoky
leather, fresh cedar, balanced hybrid) were scored on realism, balance,
clarity, safety and character use in `CANDIDATES.md`, with every gram list
summed to 10.00 g. The balanced hybrid won: the sandalwood family dominates
(3.35 g), cedar/papyrus keep it dry, iris/violet add powder, cardamom sparks
the top, and a whisper of birch tar gives the leather-smoke facet without
overpowering or endangering skin.

## Run

```bash
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only. `main.py` validates the 1–1000 character gate before
writing `/output/entry.txt`.
