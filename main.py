import os

LINE = "2:07 AM, fourth visit: one more whispered 'tomorrow' to the milk and I tell morning-you who ate the cheese you blamed on your brother."


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
        except OSError:
            pass


if __name__ == "__main__":
    main()
