# makefun-donut-duel-2

[![make.fun · u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/hassh353/makefun-donut-duel-2/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/hassh353/makefun-donut-duel-2/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

Entry for the make.fun bounty "Donut Duel: Recipes Go Head to Head".

The program writes a single English donut recipe — honey-ginger glazed
rings with a lemon finish — to `/output/entry.txt`. The recipe is built
for a first-time baker: exact weights for the dough and glaze, kneading
and proofing times, a stated frying temperature, and a short numbered
method that fits comfortably inside the 1–1000 character limit.

Ground ginger warms the crumb, honey sweetens the glaze, and lemon
keeps the finish bright instead of cloying.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Standard library only. If `/output` cannot be created, the script
falls back to `./output/` and prints the path it actually used.

## Notes

- The entry text is validated before writing: anything outside the
  1–1000 character gate raises an error instead of being saved.
- Character counting uses Python's `len()`, so spaces and line breaks
  are included in the total that is printed after each run.
- Ratios follow a standard enriched yeast dough: roughly 50% milk
  relative to flour weight, plus egg and butter for softness.
