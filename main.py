import os

LINE = (
    "Okay. Nine more minutes, no shower, yesterday's shirt, "
    "and I'm four minutes late instead of thirteen."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 160, len(line)
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
