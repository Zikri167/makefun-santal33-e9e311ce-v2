import os

TEXT = """Santal 33 at the Kitchen Table: Beginner 100 g Batch
Cosmetic-grade accords/oils, weighed as-is: perfumer's alcohol 82.8 g, sandalwood 7.0 g, iris (orris butter) 2.7 g, leather 2.1 g, cedar 1.8 g, ambroxan 1.5 g, cardamom 0.8 g, violet 0.7 g, papyrus 0.6 g. Total: 100.0 g.
1. Gloves on, ventilate, away from flame; tare a clean glass bottle on a 0.1 g scale, separate pipettes and label ready.
2. Pour in alcohol; dissolve ambroxan and orris butter in it, bottle briefly in warm water—never heat alcohol directly.
3. Add sandalwood, leather, cedar; swirl even.
4. Add violet, papyrus, then cardamom last; cap, shake, label date.
Rest cool/dark 4 weeks, shake gently every few days; strain if needed, then ready to spray.
Patch test a dab inside the elbow crease; wait 24 hours before wider use; stop if red, itchy or stinging. Avoid eyes/broken skin; keep from children.
Creamy sandalwood, powdery iris, soft leather, dry papyrus-cedar and warm ambrox glow."""

def main():
    out = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
