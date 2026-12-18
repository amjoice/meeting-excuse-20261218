from pathlib import Path

EXCUSE = "Sorry, I accepted the invite like terms and conditions without reading a single word."

def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE, encoding="utf-8")

if __name__ == "__main__":
    main()
