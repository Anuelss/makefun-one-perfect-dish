# One Perfect Dish: Rendang Sapi Padang

[![make.fun · u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/Anuelss/makefun-one-perfect-dish/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/Anuelss/makefun-one-perfect-dish/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

Entry for the [One Perfect Dish: The Indonesian Recipe Bounty](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3) on [make.fun](https://make.fun).

## What it does

`main.py` (pure Python stdlib, no dependencies) writes one concrete Indonesian recipe — **Rendang Sapi Padang**, West Sumatra's slow-braised beef in spiced coconut milk — to `/output/entry.txt`. The recipe names the dish, lists every ingredient with amounts, and gives clear steps a home cook can follow: grind the spice paste, simmer the coconut milk until the oil splits, braise the beef on the lowest heat for 3 hours, and finish with toasted coconut until the sauce clings dark and glossy.

## Run

```sh
python3 main.py
```

The program verifies its own output on every run: it reads `/output/entry.txt` back and exits non-zero unless the text matches the recipe exactly, is 1–1000 characters (987), and is not only whitespace.

## License

MIT — see [LICENSE](LICENSE).
