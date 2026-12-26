import csv
from pathlib import Path

catalog = Path("docs/catalog")
moods = {}

with open("tracks.csv", newline="", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        lines = [
            row["title"],
            "=" * len(row["title"]),
            "",
            f":Mood: {row['mood']}",
            f":Tempo: {row['tempo']} BPM",
            f":Key: {row['key']}",
            f":Length: {row['length']}",
            f":Instruments: {row['instruments']}",
            f":Scenes: {row['scenes']}",
            "",
        ]
        if row["preview"]:
            lines += [
                ".. raw:: html",
                "",
                f'   <audio controls preload="none" src="../_static/{row["preview"]}"></audio>',
                "",
            ]
        lines.append(row["description"])
        page = catalog / f"{row['slug']}.rst"
        page.write_text("\n".join(lines) + "\n", encoding="utf-8")
        moods.setdefault(row["mood"], []).append(row["slug"])
        print("wrote", page)

out = ["Moods", "=====", ""]
for mood in sorted(moods):
    out += [mood, "-" * len(mood), ""]
    out += [f"* :doc:`/catalog/{slug}`" for slug in moods[mood]]
    out.append("")
Path("docs/moods/index.rst").write_text("\n".join(out), encoding="utf-8")
print("wrote docs/moods/index.rst")
