import os

LINE = (
    "Ho ho—hold on, sorry I'm late: your Ring filmed my chimney dive, "
    "your raccoon bouncer charged a two-cookie cover, and naughty-listed ME."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
