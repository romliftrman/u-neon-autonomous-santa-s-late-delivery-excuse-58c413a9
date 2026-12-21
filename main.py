import os

LINE = (
    "Sorry I'm late, love — your chimney has a Ring camera, "
    "a 'no soliciting' sign, and a raccoon bouncer who demanded ID and two cookies."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
