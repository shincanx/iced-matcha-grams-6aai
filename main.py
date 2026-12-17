import os

TEXT = (
    "No clumps: sift 4g ceremonial matcha; whisk in 20g water at 75°C to a "
    "smooth paste, add 40g more water, whisk fast in a W for 20 seconds "
    "until foamy. Fill a glass with 120g ice, add 180g cold whole milk and "
    "12g agave syrup, stir once, then pour the matcha in a thin stream "
    "over the ice to layer. "
    "Tip: keep 1:15:45 — matcha:water:milk — creamy and green, never "
    "watery as the ice melts."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
