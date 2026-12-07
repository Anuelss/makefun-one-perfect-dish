"""One Perfect Dish: Rendang Sapi Padang.

Writes a single concrete Indonesian recipe to /output/entry.txt.
Pure stdlib (os, sys). Deterministic: same bytes on every run.
"""

import os
import sys

RECIPE = (
    "RENDANG SAPI PADANG - West Sumatra's slow-braised beef in spiced "
    "coconut milk, the dish of Lebaran feasts.\n"
    "Serves 6. Ingredients: 1 kg beef chuck in 4 cm cubes; 1 L thick "
    "coconut milk; 2 lemongrass stalks, bruised; 4 kaffir lime leaves; "
    "1 turmeric leaf; 3 cm galangal; 3 tbsp toasted grated coconut; "
    "salt; palm sugar. Spice paste: 10 dried red chillies, 8 shallots, "
    "5 garlic cloves, 3 cm ginger, 3 cm turmeric, 1 tsp coriander.\n"
    "Grind the paste smooth. Simmer the coconut milk with lemongrass, "
    "leaves and galangal until the oil splits, about 10 minutes. Stir in "
    "the paste and fry until fragrant, 5 minutes. Add the beef, bring to "
    "a gentle boil, then cook on the lowest heat, uncovered, for 3 hours, "
    "stirring every 15 minutes. The sauce thickens, "
    "darkens and clings to the meat like a dry, glossy coat. Fold in the "
    "toasted coconut for the last 30 minutes. Season; the beef should be "
    "fork-tender and dark mahogany, the sauce rich, nutty and fiercely "
    "aromatic. Serve warm with steamed rice.\n"
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
    # Read-back verification: the gate needs UTF-8 text of 1-1000 chars.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != RECIPE:
        sys.stderr.write("error: entry.txt does not match RECIPE\n")
        return 1
    if not 1 <= len(written) <= 1000:
        sys.stderr.write(
            "error: entry.txt is %d chars, outside the 1-1000 gate\n"
            % len(written)
        )
        return 1
    if not written.strip():
        sys.stderr.write("error: entry.txt is only whitespace\n")
        return 1
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
