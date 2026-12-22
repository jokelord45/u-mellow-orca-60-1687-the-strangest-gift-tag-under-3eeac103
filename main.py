import os

# Revised from a fruitcake-regifting draft: that joke is familiar, whereas
# the smoke detector "applauding" burnt toast reframes an ordinary gift
# (batteries) with a fresher twist in fewer characters.
TAG = (
    "To Dad, from the smoke detector: new batteries, so I can keep "
    "applauding your toast. Merry Christmas!"
)


def main() -> None:
    assert 1 <= len(TAG) <= 120
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TAG)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
