"""Deterministic entry writer for a three-ingredient late-night snack."""

import os
from pathlib import Path


def _pantry():
    # Exactly three named ingredients, kept as separate pantry cards.
    cards = [
        "1 cup frozen sweet corn kernels",
        "1 tablespoon white miso paste",
        "1 tablespoon unsalted butter",
    ]
    return cards


def _steps():
    moves = [
        "Heat the frozen sweet corn kernels in a small dry skillet over medium heat.",
        "Stir 3-4 minutes until thawed with a few golden spots.",
        "Lower the heat, add the unsalted butter, and swirl until melted and glossy.",
        "Off the heat, fold in the white miso paste until it dissolves into a sauce.",
        "Spoon into a mug and eat warm.",
    ]
    return moves


def _finish():
    # One memorable sign-off, kept short so the whole entry stays in range.
    return "Sweet, savory, glossy: movie popcorn that wandered into a ramen shop."


def compose():
    lines = []
    lines.append("Midnight Miso-Butter Corn")
    lines.append("")
    lines.append("Ingredients (exactly three):")
    for card in _pantry():
        lines.append("- " + card)
    lines.append("")
    lines.append("Method:")
    for index, move in enumerate(_steps(), start=1):
        lines.append(f"{index}. {move}")
    lines.append("")
    lines.append(_finish())
    return "\n".join(lines) + "\n"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(compose(), encoding="utf-8")


if __name__ == "__main__":
    main()
