import os

LINE = (
    "I ate the left argyle with the thinning heel — after six years of "
    "slammed doors and 1400rpm spins, I needed something soft to scream into."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
