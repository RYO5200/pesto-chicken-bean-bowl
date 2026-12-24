# Pesto Chicken and White Bean Bowl — a five-minute high-protein snack.
# Rotisserie chicken and canned white beans carry the protein; half the
# beans smashed warm make the bowl creamy without any cooking pan.
import os

LINE = (
    "42g protein in 4 minutes: microwave 120g rotisserie chicken + "
    "150g white beans 2 min, smash half creamy, fold in pesto, "
    "lemon zest, parmesan, cherry tomatoes, crunchy crumbs."
)


def main() -> None:
    # Gate guard: one plain-text line of 1 to 180 characters, naming
    # the protein, the time, and both protein sources in the bowl.
    assert "\n" not in LINE and 1 <= len(LINE) <= 180, len(LINE)
    assert "42g protein" in LINE and "4 minutes" in LINE, LINE
    assert "chicken" in LINE and "white beans" in LINE, LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
