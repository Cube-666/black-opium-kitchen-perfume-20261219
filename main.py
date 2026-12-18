"""Kitchen Perfumery entry: an inspired-by Black Opium recipe.

Writes one beginner DIY perfume recipe (at most 1000 characters)
to entry.txt in the output directory. The blend is original and
built only from the publicly known notes: black coffee, vanilla,
jasmine, orange blossom, pear, pink pepper, patchouli and cedar.
"""

import os
from pathlib import Path

# 30.00 g batch: 5.00 g of fragrance materials (about 17%, parfum
# strength) plus 25.00 g of perfumer's alcohol. The dark, sweet
# coffee-vanilla core carries the blend; the white flowers soften
# it, pear and pink pepper lift the opening, and patchouli with
# cedarwood gives the dry, woody base.
RECIPE = """Midnight Coffee Vanilla (inspired-by, not the original formula)
30.00g batch, about 17% fragrance:
Top: pear accord 0.60g, pink pepper essential oil 0.15g.
Heart: black coffee absolute 0.75g, jasmine absolute 0.60g, orange blossom absolute 0.45g.
Base: vanilla absolute 1.80g, patchouli essential oil 0.30g, cedarwood essential oil 0.35g.
Perfumer's alcohol (96%) 25.00g. Total 30.00g.
Method: In a clean glass beaker on a scale, weigh base, then heart, then top notes; warm briefly in lukewarm water if absolutes are thick, and stir until even. Add alcohol slowly, stir, funnel into a dark spray bottle, and label with the date.
Macerate 3-4 weeks somewhere cool and dark, shaking gently daily for the first week, then rest 48 hours. Coffee and vanilla deepen as it cures.
Safety: Patch-test on the inner elbow for 24 hours; stop if redness or itching appears. Check suppliers' allergen and usage limits, keep off eyes and broken skin, away from flames and children."""


# Grams as written in the recipe, in the same order, alcohol last.
# They must add up to the stated 30.00 g batch total.
GRAMS = (0.60, 0.15, 0.75, 0.60, 0.45, 1.80, 0.30, 0.35, 25.00)


def main() -> None:
    """Write the recipe text to entry.txt in the output directory."""
    assert len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} characters"
    assert abs(sum(GRAMS) - 30.00) < 1e-9, f"grams sum to {sum(GRAMS)}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
