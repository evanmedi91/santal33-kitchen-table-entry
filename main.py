#!/usr/bin/env python3
"""Creamy Woods, Kitchen Scale - beginner creamy sandalwood formula (100 g)."""

import os

# Ingredient weights in grams. Total must be exactly 100.0 g.
INGREDIENTS = [
    ("Sandalwood oil", 18.00),
    ("Cedarwood oil", 14.00),
    ("Cardamom oil", 3.00),
    ("Iris / orris accord", 6.00),
    ("Violet leaf accord", 2.00),
    ("Ambroxan-type material", 8.00),
    ("Leather accord", 4.00),
    ("Musk accord", 10.00),
    ("Iso E Super-type material", 15.00),
    ("Carrier (DPG or IPM)", 20.00),
]

ENTRY_TEXT = """Creamy Woods, Kitchen Scale

An original beginner perfume formula inspired by the creamy-woody sandalwood style often associated with Santal 33. This is an inspired-by interpretation only; it is NOT the original brand recipe, not a copy of any proprietary formula, and not affiliated with or endorsed by any brand.

Batch size: 100.00 g total, weighable on an ordinary kitchen scale that reads to 0.1 g or better (0.01 g is easier for the smallest ingredients).

Formula
-------
Ingredient                         Grams    Percent
Sandalwood oil                     18.00 g    18.0%
Cedarwood oil                      14.00 g    14.0%
Cardamom oil                        3.00 g     3.0%
Iris / orris accord                 6.00 g     6.0%
Violet leaf accord                  2.00 g     2.0%
Ambroxan-type material              8.00 g     8.0%
Leather accord                      4.00 g     4.0%
Musk accord                        10.00 g    10.0%
Iso E Super-type material          15.00 g    15.0%
Carrier (DPG or IPM)               20.00 g    20.0%
--------------------------------  -------    ------
TOTAL                             100.00 g   100.0%

Why this shape works for a beginner
-----------------------------------
- Sandalwood and cedarwood form the creamy, dry woody backbone.
- Cardamom gives the green-spicy opening; violet leaf keeps it fresh and leafy.
- Iris/orris softens the woods into a powdery, creamy texture.
- The ambroxan-type and Iso E Super-type materials add warmth, diffusion, and a smooth woody aura.
- A small leather accord adds depth without turning the blend harsh.
- Musk rounds the dry-down, and the carrier (DPG or IPM) makes the concentrate easier to weigh, mix, and later dilute.

Weighing steps (kitchen scale)
------------------------------
1. Put a clean, dry glass beaker or jar on the scale and tare it to zero.
2. Add the carrier first (20.00 g DPG or IPM) so later additions dissolve and blend more easily. Tare again, or note the running total.
3. Weigh in the large materials one at a time, taring between each: sandalwood oil 18.00 g, cedarwood oil 14.00 g, Iso E Super-type material 15.00 g, musk accord 10.00 g.
4. Continue with the medium materials: ambroxan-type material 8.00 g, iris/orris accord 6.00 g, leather accord 4.00 g.
5. Finish with the small, strong materials last, adding slowly with a pipette: cardamom oil 3.00 g, then violet leaf accord 2.00 g.
6. Check the final reading: the batch should total 100.00 g. If you overshoot a small ingredient, do not try to remove it; note the actual weight and scale the next batch instead.
7. Stir gently with a clean glass rod until fully uniform. If any material is solid or waxy, warm the closed jar briefly in lukewarm (not hot) water and stir again.

Maceration
----------
- Seal the jar, label it with the name and date, and store it in a cool, dark place away from sunlight.
- Shake gently once a day for the first few days.
- Resting note: let the sealed blend rest for a full 2 weeks before judging it. The cardamom and violet leaf start bright and sharp, then fold into the sandalwood; at two weeks the creaminess, leather, and musk read as one smooth woody accord instead of separate ingredients. If it still smells harsh, rest it another week rather than adding more material.
- Smell on a paper strip after a few days, then again at the 2-week mark to compare; the creamy woods usually become rounder and less sharp as the blend settles.
- To wear it, dilute a small test amount first (for example, blend a little concentrate into perfumer's alcohol) and judge the strength on skin before diluting the whole batch.

Safety
------
- For external use only. Do not ingest; keep away from children and pets.
- Patch test first: apply a small diluted amount to the inner elbow and wait 24 hours. Stop use if irritation, redness, or itching occurs.
- Keep away from open flame and heat while mixing and storing; some materials and dilutions are flammable.
- Avoid contact with eyes and broken skin. Wash hands after handling concentrates.
- Check the safety data and usage limits (for example IFRA guidance) for each material you buy, and follow the supplier's instructions; limits vary by material and product type.
- This formula is a starting point for learning, not a finished commercial product.
"""


def main() -> None:
    total = round(sum(grams for _name, grams in INGREDIENTS), 2)
    assert total == 100.0, f"Formula total must be 100.0 g, got {total} g"

    print(ENTRY_TEXT)
    print(f"Verified total: {total:.2f} g")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY_TEXT)
        print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()
