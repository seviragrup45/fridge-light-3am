import os

LINE = "I saw you eat the last cold lasagna corner at 3 a.m., whisper 'just leveling it,' and plan to blame Dad at breakfast — I turned on; you got exposed."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
