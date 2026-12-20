import os

LINE = (
    "2:06 AM. You drank from the carton, saved 40ml like a retirement fund, "
    "and left me open. I'm cold, not patient."
)


def write_entry(path):
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        return True
    except OSError:
        return False


def main():
    assert len(LINE) <= 139, len(LINE)
    targets = ["/output/entry.txt"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append(os.path.join(".", "output", "entry.txt"))
    for target in targets:
        write_entry(target)
    print(LINE)


if __name__ == "__main__":
    main()
