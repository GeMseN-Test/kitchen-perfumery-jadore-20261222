import os

RECIPE = (
    "Golden Orchard, inspired by J'adore (original blend) — one 30.00g spray, 20% fragrance oils rated for skin use. "
    "Tare a glass on a 0.01g scale once, add perfumer's alcohol 24.00g, then pipette by checkpoint: "
    "base musk 0.40g, vanilla 0.35g, cedar 0.25g, blackberry 0.20g (reads 25.20g, swirl); "
    "heart jasmine 0.85g, lily-of-the-valley 0.55g, tuberose 0.50g, rose 0.45g, freesia 0.40g, "
    "orchid 0.30g, plum 0.25g, violet 0.20g (reads 28.70g, swirl); "
    "top pear 0.35g, magnolia 0.25g, melon 0.20g, peach 0.20g, mandarin 0.15g, bergamot 0.15g (reads 30.00g). "
    "Cap, label with the date, macerate 14 days in a dark cupboard, shaking gently every other day. "
    "Patch-test one spray inside your elbow and wait 24 hours; skip broken skin, keep from eyes and flame."
)


def main():
    assert 1 <= len(RECIPE) <= 900
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
