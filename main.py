"""Your Pillow Texts You at Midnight: one short funny line."""

LINE = (
    "u up? It's your pillow. Stop punching me into shape, then crying "
    "into the shape you made — I have feelings, mostly filling."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
