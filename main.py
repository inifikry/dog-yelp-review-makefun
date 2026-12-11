"""Write the dog's one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "4/5. Landlord Dave reheats salmon at 1 a.m., filling the flat with "
    "promises he eats alone; forgiven because my bed is rebuilt from "
    "warm laundry nightly and the sunny rug is mine. Would renew."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
