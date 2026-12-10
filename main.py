#!/usr/bin/env python3
"""Donut Duel entry: writes one beginner-friendly donut recipe."""
import os

def entry_text() -> str:
    lines = [
        "Honey-Ginger Glazed Donuts (makes 8)",
        "Dough: 300g strong flour, 40g sugar, 7g instant yeast, 1 tsp salt,",
        "1 tsp ground ginger, 150ml warm milk (38C), 1 egg, 40g soft butter.",
        "Glaze: 120g icing sugar, 2 tbsp honey, 1 tbsp lemon juice,",
        "2 tbsp warm water, pinch of salt, 1 tsp lemon zest.",
        "1. Mix flour, sugar, yeast, salt and ginger. Add milk and egg;",
        "knead 8 minutes until smooth. Knead in butter, then 3 minutes more.",
        "2. Cover; proof somewhere warm 60-75 minutes, until doubled.",
        "3. Roll to 1.5cm thick on a floured surface. Cut 8 rings (8cm)",
        "with 3cm holes; rest each on a floured parchment square.",
        "4. Cover; proof again 30-40 minutes, until puffy.",
        "5. Heat 5cm neutral oil to 175C. Fry 2-3 at a time, 60-75 seconds",
        "per side, until deep golden. Drain on a rack for 2 minutes.",
        "6. Whisk glaze until pourable. Dip warm donuts once, let excess",
        "drip off, rest 10 minutes to set. Best eaten the same day.",
    ]
    return "\n".join(lines)

def character_count(text: str) -> int:
    return len(text)  # spaces and line breaks included

def validate(text: str) -> None:
    count = character_count(text)
    if not 1 <= count <= 1000:
        raise ValueError(f"entry is {count} characters; must be 1-1000")

def write_entry(text: str) -> str:
    for folder in ("/output", "output"):  # preferred, then fallback
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")

def main() -> None:
    text = entry_text(); validate(text)
    path = write_entry(text); print(text)
    print(f"\n[{character_count(text)} characters written to {path}]")

if __name__ == "__main__":
    main()
