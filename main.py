import os

ENTRY = """Santal 33, kitchen-table version (100 g batch)
Weigh into a clean glass beaker:
82 g perfumer's alcohol (96% ethanol)
5 g sandalwood oil
3 g cedarwood oil
2.5 g leather accord
2 g ambroxan
1.5 g iris (orris) butter
1.5 g cypriol oil (the papyrus note)
1 g cardamom oil
0.5 g violet leaf absolute
1 g dipropylene glycol
Total: 100 g.
1. Stir the oils and ambroxan into the glycol until dissolved, iris butter last; warm the beaker in your hands if cloudy.
2. Add the alcohol slowly, stirring. Pour into a dark glass bottle and cap it tight.
3. Macerate in a cool, dark cupboard for 2 weeks, shaking gently once a day in the first week. Then cure 1 more week untouched: the sandalwood, iris and leather settle into that dry, creamy wood.
4. If it looks hazy, pass it through a coffee filter, then decant into a spray bottle.
Patch test first: dab a little inside your elbow, wait 24 hours, and do not wear it if you get itching or redness. Flammable: keep away from flame, eyes and broken skin."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
