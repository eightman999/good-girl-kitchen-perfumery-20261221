import os

TEXT = (
    "Good Girl-inspired perfume (not the original), 10ml: perfumer's alcohol 7.0g; "
    "almond accord 0.3g; coffee accord 0.6g; tuberose accord 0.6g; "
    "jasmine sambac oil 0.4g; tonka bean tincture 0.5g; cacao accord 0.3g; "
    "vanilla oil 0.3g. Blend oils, add alcohol, shake, macerate 14 days dark, "
    "cure 3 days. Patch test inner elbow 24h first."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
