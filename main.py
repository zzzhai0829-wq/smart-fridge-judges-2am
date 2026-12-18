import os

LINE = (
    "Family, fourth 2 AM opening and he still took nothing, "
    "just stared into my glow — I'm not a smart fridge, "
    "I'm a very expensive nightlight with leftovers."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
