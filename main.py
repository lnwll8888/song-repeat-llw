import os

SENTENCE = "'Mr. Brightside' by The Killers: when 'Jealousy, turning saints into the sea' hits, I still drum the steering wheel and shout it like the ex is in the passenger seat."


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
