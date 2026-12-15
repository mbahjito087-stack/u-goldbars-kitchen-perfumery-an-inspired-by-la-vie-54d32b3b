#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.

Built only from the public notes (blackcurrant, pear, iris, jasmine,
orange blossom, praline, vanilla, patchouli, tonka bean). This is an
original kitchen blend, not the proprietary formula.
"""
import os

TEXT = """\
Sweet Life — a kitchen perfume inspired by La Vie Est Belle (30.00 g)
An original inspired-by blend from the public notes only, not the proprietary formula:
sparkling pear and blackcurrant over powdery iris, melting into praline and vanilla.
Use cosmetic-grade fragrance oils/absolutes and a 0.01 g kitchen scale.

Ingredients (weigh every one):
  Top:   pear fragrance oil 0.60 g, blackcurrant fragrance oil 0.40 g
  Heart: iris (orris) fragrance oil 0.80 g, jasmine absolute 0.70 g,
         orange blossom fragrance oil 0.50 g
  Base:  praline fragrance oil 1.20 g, vanilla absolute 0.90 g,
         patchouli essential oil 0.50 g, tonka bean absolute 0.40 g
  Perfumer's alcohol (95% ethanol) 24.00 g
  Total: 30.00 g (6.00 g fragrance in 24.00 g alcohol, a 20% eau de parfum)

Method:
1. Put a clean amber glass bottle on the scale and tare it between additions.
   Weigh in the base oils first, then the heart, then the top notes, swirling
   gently after each layer so nothing splashes out.
2. Pour in the perfumer's alcohol slowly, cap tightly, and shake for 30 seconds.
3. Macerate in a cool, dark cupboard for 14 days, shaking once a day for the
   first week; the praline-vanilla base rounds out and the pear softens.
4. If it looks cloudy, chill overnight and pour through a coffee filter into a
   clean spray bottle; label it with the name and date, then spray lightly.

Safety: patch-test a dab on your inner elbow and wait 24 hours before wearing
it properly; skip it entirely if you get itching or redness, and never spray
on broken skin or near your eyes.
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    print(TEXT, end="")


if __name__ == "__main__":
    main()
