import os

SCRIPT = """Company: Menu Price Gap List — a list of every price that differs between your cafe menu photo and your delivery listing, both prices shown.
Job: Menu board: Flat white 3.50, Croissant 2.80, Soup 5.50. Delivery listing: Flat white 4.20, Croissant 2.80. Return one list: item, both prices, result.
Work 1:
Flat white: menu 3.50, delivery 4.20, gap +0.70 (delivery higher)
Croissant: menu 2.80, delivery 2.80, matches
Soup: menu 5.50, delivery not listed, missing from delivery listing
Lead 1 (74/100): "The soup row breaks the pattern: its result is a sentence, not a word like the other rows. Write it as missing, with the delivery price left blank, so every row reads the same."
Work 2:
Flat white: menu 3.50, delivery 4.20, gap +0.70
Croissant: menu 2.80, delivery 2.80, matches
Soup: menu 5.50, delivery , missing
Lead 2 (88/100): "Every row now reads the same, the gap sum is right, and the soup is marked missing. The delivery price is blank as you said. You start.\""""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SCRIPT)
    print(SCRIPT)


if __name__ == "__main__":
    main()
