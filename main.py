import os

LINE = (
    "I didn't drop you; my orange light blinked SOS, 38 devices piled on, "
    "and the neighbour's microwave out-shouted your one bar — I fainted professionally."
)


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
