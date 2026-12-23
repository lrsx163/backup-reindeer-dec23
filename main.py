"""Write the one-line entry naming Santa's backup reindeer."""

import os

ENTRY = (
    "Santa's backup reindeer is Greg, Rudolph's understudy: "
    "nose unlit, headlamp charged, union card in hoof, "
    "still no song about him."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
