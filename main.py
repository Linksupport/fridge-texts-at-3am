import os
import sys

FINAL_LINE = "You opened me 14 times tonight and I acted surprised every time. That is what love looks like from in here. The pizza says hi."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(FINAL_LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(FINAL_LINE)
    print(FINAL_LINE)
    print(f"[{len(FINAL_LINE)} chars -> {path}]", file=sys.stderr)


if __name__ == "__main__":
    main()
