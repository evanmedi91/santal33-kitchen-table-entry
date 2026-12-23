"""Creamy Woods, Kitchen Scale -- writes the entry text to /output/entry.txt."""
import os

TEXT = "Santal 33, kitchen-table version (100 g batch, ~15% perfume oil). Weigh: sandalwood oil 6 g, cedarwood 3 g, ambroxan 2 g, iris butter 1 g, violet leaf absolute 0.5 g, cardamom oil 1 g, papyrus oil 0.5 g, leather accord 1 g, perfumer's alcohol 85 g. Warm the iris butter gently until liquid, stir in the woods, ambroxan and leather first, then papyrus, violet and cardamom last so the green sparkle survives. Add the alcohol, shake 30 seconds, seal in amber glass. Macerate in a dark cupboard 4 weeks, shaking weekly; the cardamom softens and the sandalwood turns creamy. Rest 48 hours after bottling, then wear: dry cardamom and violet over powdery iris, settling into warm sandalwood, cedar and a soft leather-papyrus hum. SAFETY: patch-test a drop on the inner elbow and wait 24 hours before wearing; stop if it itches or reddens. Keep away from eyes, flames and children; do not use on broken skin or if pregnant without medical advice."
LIMIT = 1000


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(TEXT) <= LIMIT and TEXT.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
