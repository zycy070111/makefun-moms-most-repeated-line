"""Put Your Jacket On, Eat Something Warm, Call Me When You Get There — make.fun entry for u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = 'Put your jacket on, eat something warm, and call me the second you get there — I worry until I hear your voice.'

def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"entry is {len(LINE)} chars, limit 200"
    write_entry(os.path.join(out_dir, "entry.txt"), LINE)

if __name__ == "__main__":
    main()
