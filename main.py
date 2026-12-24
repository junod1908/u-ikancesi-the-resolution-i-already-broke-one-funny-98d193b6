import os
from pathlib import Path

LINE = "My New Year's resolution was to stop swearing; I hit my elbow on the counter and coined a swear so new, the toaster flinched."
assert 1 <= len(LINE) <= 160, len(LINE)

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
