import os

ENTRY = """Inspired-by Black Opium, beginner batch (~35ml, 20% scent, not an exact copy)
Weigh on a 0.1g scale into a clean glass beaker:
24.0g perfumer's alcohol (190-proof/96% ethanol)
1.4g vanilla absolute
1.1g coffee absolute
0.9g jasmine absolute
0.8g orange blossom absolute
0.6g pear accord (fragrance-grade)
0.5g patchouli essential oil
0.4g cedarwood essential oil
0.3g pink pepper essential oil
Total 30.0g. If absolutes are thick, warm sealed beaker in warm water 5 min.
Mix: patchouli, cedar, vanilla, coffee first; swirl. Add jasmine, orange blossom, then pear, pink pepper. Pour in alcohol slowly, swirl 1 min until clear. Funnel into dark glass spray bottle, cap tight.
Macerate cool/dark 14 days, shake gently daily; cure 7 more days (3 weeks total) so coffee-vanilla melds. If cloudy, chill overnight, coffee-filter.
Safety: flammable; keep from flame/eyes. Patch test: 1 spray inner elbow, wait 24h; do not use if itching/red/burning. Wash with soap if irritated. External use only.
"""

def validate_entry(text):
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    return text


def write_entry(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(validate_entry(ENTRY), out_dir)

if __name__ == "__main__":
    main()
