"""Entry untuk bounty resep tiga bahan yang terasa mahal.

Program kecil ini menulis satu baris resep ke entry.txt di direktori
output. Barisnya adalah chocolate pot: cokelat hitam, krim, dan garam
laut serpih. Tiga bahan sederhana, tapi disajikan seperti dessert
restoran.
"""

import os

# Baris resep final. Tiga bahan disebut di depan supaya juri langsung
# melihatnya, lalu triknya: krim mendidih dituang ke cokelat cincang,
# didiamkan semenit supaya meleleh merata, diaduk sampai mengilap,
# didinginkan dalam cangkir espresso, dan ditutup serpihan garam.
# Porsi kecil + garam serpih adalah yang membuatnya terasa seperti
# dessert restoran, bukan puding cokelat biasa.
RECIPE_LINE = (
    "70% dark chocolate, cream, flaky sea salt: drown chopped chocolate "
    "in hot cream, rest 1 minute, stir silky-glossy, chill in espresso "
    "cups under salt flakes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE_LINE + "\n")
    print(f"wrote {len(RECIPE_LINE)} chars to {path}")


if __name__ == "__main__":
    main()
