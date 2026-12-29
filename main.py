"""Monday Ate My Alarm: one funny excuse line, written to entry.txt."""

import os

LINE = (
    "My alarm clock faked its own death, left a tiny chalk outline, "
    "and my cat held a funeral so solemn I overslept out of respect."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
