# The Product Photo Prompt Formula

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/competitions/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![make.fun rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rangga-jakti/product-photo-formula/rank.svg)](https://make.fun/competitions/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rangga-jakti/product-photo-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable product photo prompt formula: one fill-in template that locks
background, angle, lens, and lighting so every shot in a set matches, plus a
worked example and a short negative prompt. Swap only the product,
background, and scale prop between shots. Version two adds product size,
a three-shot set, glass and metal hot-spot handling, and one focal test:
the label must stay readable at thumbnail size.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (or `/output` by default).
The program asserts the 780 character and 120 word gates and the
thumbnail label test before writing.
