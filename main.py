#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — writes one short DIY recipe to /output/entry.txt."""
import os
import sys

RECIPE = (
    "Madam Moiselle 10ml orange 4, mandarin 3, bergamot FCF 2, orange blossom 2, "
    "Turkish rose 4, jasmine 3, ylang ylang 2, mimosa 1, patchouli 3, white musk 2, "
    "vanilla 2, vetiver 2, tonka 1, opoponax 1 drop, 8ml ethanol. "
    "Macerate 4wk dark, shake weekly, filter. Patch-test; avoid sun."
)


# The 14 public notes of the Madam Moiselle profile, in pyramid order.
NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
)


def _check(text: str) -> None:
    # Gate from the kit: 1-280 characters, UTF-8, not only whitespace, one line.
    assert 1 <= len(text) <= 280, f"recipe is {len(text)} chars, gate is 1-280"
    assert text == text.strip() and "\n" not in text
    text.encode("utf-8")
    # Fidelity: every one of the 14 public notes must be named in the recipe.
    missing = [n for n in NOTES if n not in text]
    assert not missing, f"recipe is missing notes: {missing}"


def main() -> int:
    text = RECIPE.strip()
    _check(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
