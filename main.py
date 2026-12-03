#!/usr/bin/env python3
"""One Pan, One Perfect Omelette -- make.fun entry.

Writes the recipe text to the output path resolved as:
ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
-> /output/entry.txt -> ./entry.txt (last resort only).
"""

import os
import sys
from pathlib import Path

OMELETTE_TEXT = """ONE PAN, ONE PERFECT OMELETTE -- serves 1, 6 minutes

You need: 3 large eggs, 1 tbsp butter, 2 tbsp milk, 1/4 tsp salt, pepper, 1/4 cup grated Gruyere, 2 tbsp diced ham, 1 tsp chives.

1. Whisk eggs, milk, salt and pepper 30 seconds until just combined.
2. Heat a 20 cm non-stick pan on medium 1 minute. Melt butter until foamy; swirl to coat.
3. Pour in eggs. Drag set edges to the centre 20 seconds, tilting the pan so raw egg fills the gaps.
4. When the top is glossy, barely runny (1 minute), scatter cheese and ham on one half. Cook 30 seconds.
5. Fold, slide onto a warm plate, rest 30 seconds -- the inside turns creamy from its own heat.

VARIATIONS
- Green Goddess: spinach, feta, lemon zest, dill.
- Midnight Breakfast: crispy bacon, kimchi, sriracha mayo.

TIPS -- FLUFFY, GOLDEN, NEVER RUBBERY
1. Medium heat only; high heat browns eggs before they set.
2. Take the pan off 30 seconds early; it keeps cooking.
3. A glossy centre is creamy, not raw -- rubber comes from the extra minute."""

def resolve_entry_path():
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        candidate = Path(entry_out)
        if candidate.is_dir() or entry_out.endswith(("/", os.sep)):
            return candidate / "entry.txt"
        return candidate
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def save_entry(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(OMELETTE_TEXT, encoding="utf-8")
    return path


def main():
    target = resolve_entry_path()
    try:
        save_entry(target)
    except OSError:
        target = Path.cwd() / "entry.txt"
        save_entry(target)
    sys.stdout.write(OMELETTE_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
