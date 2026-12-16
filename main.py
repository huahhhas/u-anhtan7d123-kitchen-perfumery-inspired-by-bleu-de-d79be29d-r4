import os

ENTRY = "Midnight Citrus Timber, inspired by Bleu de Chanel (50 g)\n\nWeigh into a clean glass bottle (0.1 g scale):\nTop: lemon 1.8 g, mint 0.7 g.\nHeart: grapefruit 1.6 g, ginger 1.1 g.\nBase: cedarwood 2.0 g, sandalwood 1.9 g, incense 0.9 g.\nOils total 10.0 g; add 40.0 g perfumer's alcohol (95%) for 50.0 g.\n\nAdd base, then heart, then top last so bright notes don't flash off. Cap, roll gently 1 minute. Macerate 14 days in a cool dark cupboard, rolling daily week one, then resting. If cloudy, chill overnight and coffee-filter it.\n\nPatch test: dab one diluted drop inside the elbow, wait 24 hours, wear only with no itching/redness. Avoid broken skin and eyes; keep sprayed skin out of strong sun 12 hours (citrus can irritate). Store capped, upright, dark.\n"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
