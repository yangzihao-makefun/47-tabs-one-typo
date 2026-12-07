import os
LINE = "I opened 47 tabs to fix one typo because tab 12 said it was a feature, tab 30 blamed the font, and tab 47 was just me Googling how to close tabs."
def get_line():
    return LINE
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_line() + "\n")
    except OSError:
        pass
    print(get_line())
if __name__ == "__main__":
    main()
