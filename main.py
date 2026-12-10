"""Put Your Jacket On, Eat Something Warm, Call Me When You Get There — make.fun entry for u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = 'Put your jacket on, eat something warm, and call me the second you get there — I worry until I hear your voice.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
