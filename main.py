import os

TEXT = (
    "Inspired-by Good Girl perfume (not the original), 10ml beginner batch: "
    "perfumer's alcohol 7.0g; almond accord 0.3g; coffee accord 0.6g; "
    "tuberose accord 0.6g; jasmine sambac 0.4g; tonka bean tincture 0.5g; "
    "cacao accord 0.3g; vanilla 0.3g. Steps: blend all oils in a glass vial, "
    "add alcohol, cap and shake 30 seconds. Macerate 14 days in a cool dark "
    "place, shaking daily, then cure 3 more days. Safety: patch test a drop "
    "on the inner elbow and wait 24 hours; do not use on broken skin; keep "
    "away from eyes and flames."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
