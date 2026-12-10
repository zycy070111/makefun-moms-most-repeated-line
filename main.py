"""Put Your Jacket On, Eat Something Warm, Call Me When You Get There — make.fun entry for u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = 'Put your jacket on, eat something warm, and call me the second you get there — I worry until I hear your voice.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"entry is {len(LINE)} chars, limit 200"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was written: a truncated or empty entry must fail loudly.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the entry"

if __name__ == "__main__":
    main()
