#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by recipe (not Chanel's formula)."""
import os

# (note, grams) -- public notes only; weighable on a 0.1 g kitchen scale.
TOP = [("lemon oil (FCF)", 1.6), ("mint oil", 0.4)]
HEART = [("grapefruit oil (FCF)", 1.4), ("ginger oil", 0.8)]
BASE = [("cedarwood oil", 2.4), ("sandalwood oil", 2.4), ("incense oil", 1.0)]
ALCOHOL_G = 40.0  # perfumer's alcohol, ~96%

def fmt(items):
    return ", ".join(f"{name} {g:.1f} g" for name, g in items)

def build():
    oils = sum(g for _, g in TOP + HEART + BASE)
    total = oils + ALCOHOL_G
    assert abs(oils - 10.0) < 1e-9, oils
    assert abs(total - 50.0) < 1e-9, total
    text = (
        "Blue Kitchen: original inspired-by blend (not Chanel's proprietary formula), 50.0 g.\n"
        f"Top: {fmt(TOP)}. Heart: {fmt(HEART)}. Base: {fmt(BASE)}. "
        f"Perfumer's alcohol {ALCOHOL_G:.1f} g. Oils {oils:.1f} g = 20%.\n"
        "Mix: tare a clean glass bottle on a 0.1 g scale. Add base oils, then heart, then top; "
        "swirl 30 seconds. Add alcohol, cap, shake gently 1 minute. Macerate 14 days in a cool, "
        "dark cupboard, shaking briefly daily; rest 2 days, decant to a spray bottle, leaving sediment.\n"
        "Safety: alcohol is flammable — keep from flames/heat. Allergens: limonene, linalool, "
        "citral; FCF citrus lowers sun sensitivity. Patch test: dab a drop inside the elbow, "
        "wait 24 hours; stop if it itches or reddens. External use only."
    )
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip()
    return text

def main():
    text = build()
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    except OSError:
        pass  # local run: stdout below is the entry
    print(text)

if __name__ == "__main__":
    main()
