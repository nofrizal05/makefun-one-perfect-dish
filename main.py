"""Rendang Sapi Padang — one perfect Indonesian dish.

Writes the complete recipe to /output/entry.txt (the file the
make.fun gate reads: UTF-8 text, 1-1000 characters) and prints
the same text to stdout.

Stdlib only. No network, no randomness, no time, no secrets:
the output is byte-identical on every run.
"""

import os

RECIPE = """RENDANG SAPI PADANG - West Sumatra's slow-cooked beef in spiced coconut milk: dark, oily, intensely savoury. Serves 6.

INGREDIENTS
1 kg beef chuck, 5 cm cubes; 1.5 L thick coconut milk; 2 lemongrass, bruised; 3 daun jeruk (kaffir lime leaves); 1 daun kunyit, knotted; 3 cm lengkuas, bruised; 2 tbsp tamarind water; 1 tsp salt; 1 tbsp gula merah (palm sugar).
BUMBU: 10 dried red chillies, soaked; 8 shallots; 5 garlic cloves; 3 cm turmeric; 3 cm ginger; 5 kemiri (candlenuts); 1 tsp coriander seeds.

METHOD
1. Blend the bumbu smooth. Fry in 2 tbsp oil, medium heat, 5 minutes, until fragrant and red.
2. Add the coconut milk, lemongrass, daun jeruk, daun kunyit and lengkuas. Simmer gently, stirring so the milk never splits.
3. Add beef, tamarind water, salt and gula merah. Simmer, lowest heat, uncovered, 3-4 hours, stirring every 20 minutes.
4. Done when the sauce is a dark, oily coat clinging to the beef - true rendang kering. Rest 15 minutes.
Serve with warm rice; better the next day."""


def main() -> None:
    text = RECIPE
    # The gate reads /output/entry.txt (UTF-8, 1-1000 characters).
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            break
        except OSError:
            continue
    print(text)


if __name__ == "__main__":
    main()
