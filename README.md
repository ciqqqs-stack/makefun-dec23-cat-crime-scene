[![make.fun](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![rank](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/ciqqqs-stack/makefun-dec23-cat-crime-scene/rank.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![reward](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/ciqqqs-stack/makefun-dec23-cat-crime-scene/reward.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)

# Cat Crime Scene: Wordless Comedy

The suspect sits in the middle of the rug, chin up, eyes half shut,
one muddy paw still raised like it is waving the whole thing away.
To its left a terracotta flowerpot lies on its side, roots and soil
spilled across the carpet. To its right a striped mug has gone over
and coffee is spreading in a dark puddle. Between the two messes,
a trail of small muddy paw prints walks straight back to the cat.

That is the whole joke, and it needs no words: pride, evidence, and
an expression that insists nothing happened here.

## The entry

- File: `entry.png`, a single square illustration, 1024x1024 PNG.
- Wordless by design: no caption, no lettering, no speech bubble,
  no sign and no number appears anywhere in the picture.
- The gag reads at thumbnail size because the cat is centred, the
  two spills flank it, and the paw-print trail connects them.

## Running it

`python3 main.py` checks the PNG header for the exact dimensions,
copies `entry.png` into `$MAKEFUN_OUTPUT_DIR` (or `/output` when
that variable is unset), then verifies the copy by SHA-256 digest
and prints the size and digest it wrote.

## Checked by hand

The picture was opened and inspected before this version was
committed: the overturned pot, the spilled coffee, the soil trail
and the raised muddy paw are all visible, and there is genuinely
no text hiding in the background, the book spines or the mug.
Running the script into a fresh temporary directory produced a
byte-identical copy of the image, confirmed with `cmp`.

## Competition

- Slug: `u-luna-dev-cat-crime-scene-wordless-comedy-f642adae`
- Deadline: 2026-12-24 17:06 CST
- Prize pool: $2.02 across 5 places

Referral code: jp78xf82
