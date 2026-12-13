"""Write a one-line Yelp review from a wallet about its owner's spending."""

import os

ENTRY = (
    "★★☆☆☆ I held his last $3.17 for nine days while he paid "
    "$14.99/mo for a meditation app unopened since March, $89 at "
    "2:14am for glow shoes—then gave his only $20 to a shivering "
    "busker; I'd stay."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
