"""Remove the "by Abo Fahad" credit from a finished deck.

    python3 remove_signature.py deck.pptx            # overwrites deck.pptx
    python3 remove_signature.py deck.pptx out.pptx   # writes a copy

Deletes every shape named "Signature" on every slide.
"""
import sys

from pptx import Presentation

SIGNATURE_NAME = "Signature"


def remove_signature(src, dst=None):
    prs = Presentation(src)
    removed = 0
    for slide in prs.slides:
        for shape in list(slide.shapes):
            if shape.name == SIGNATURE_NAME:
                shape._element.getparent().remove(shape._element)
                removed += 1
    prs.save(dst or src)
    return removed


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    n = remove_signature(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(f"removed {n} signature box(es)")
