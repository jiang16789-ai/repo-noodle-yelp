import os

# Revision 2: the review lands its turn in the last clause, and the two stars
# carry the whole night: the sink, the mug, the hour, the company.
LINE = "★★☆☆☆ 2:14 a.m., third packet this week, eaten over the sink beside the unwashed mug. Two stars. Broth: fine. Date: sad. I'm the most stable thing in your life, and I'm dissolving."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
