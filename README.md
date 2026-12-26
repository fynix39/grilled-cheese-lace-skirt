# The Lace Skirt — One-Line Grilled Cheese

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![make.fun rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/fynix39/grilled-cheese-lace-skirt/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![make.fun reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/fynix39/grilled-cheese-lace-skirt/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

A tiny Python program that writes a one-sentence grilled cheese recipe to
`entry.txt` in the output directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable (default `/output`).

The recipe in one line: grated aged cheddar and mozzarella layered
edge-to-edge on thick sourdough, mayonnaise spread thinly on the outsides
instead of butter, cooked low in a dry skillet four minutes a side — and
the trick that gives the entry its name, loose cheddar fried around the
sandwich so it sets into a crisp lace skirt. One sentence, 194 characters,
cookable exactly as written.

Run it with:

```sh
python3 main.py
```

Standard library only. The program validates the line against the
1–200 character, one-sentence gate before writing and reads the file back
to verify the exact bytes. Licensed under the MIT License; see `LICENSE`.
