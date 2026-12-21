import os

LINE = (
    "2:06 a.m., third visit: I hold 14 magnets, 3 report cards, and "
    "your ex's photo you 'threw out' in 2021. Tonight we discuss custody."
)

assert 1 <= len(LINE) <= 139


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", os.path.join(os.getcwd(), "output")])
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE)
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
