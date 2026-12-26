"""Write the one-line ramen recipe to entry.txt."""

import os
from pathlib import Path

TEXT = (
    "Simmer 10 g kombu and 4 dried shiitake in 1 L water 20 min, "
    "stir in a tare of 30 g white miso and 10 g tahini, "
    "boil 100 g fresh noodles 90 s, "
    "top with a yolk cured 6 h in soy and sliced scallion."
)


def main():
    assert len(TEXT) <= 199, len(TEXT)
    assert "\n" not in TEXT
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
