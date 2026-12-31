"""Chercher un lemme français, avec ou sans personne. / Search a French lemma, optionally with an entity.

    python examples/search.py voir
    python examples/search.py renier person:BP2740
"""
import csv
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return csv.DictReader(f.read().splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)


def main(lemma, entity=None):
    verses = {v["ref"]: v["text"] for v in read(DATA / "verses.tsv")}
    lemma_refs, entity_refs = {}, set()
    for path in sorted((DATA / "words").glob("*.tsv")):
        for w in read(path):
            if w["lemma"] == lemma:
                lemma_refs.setdefault(w["ref"], []).append(w["word"])
            if entity in [e.rstrip("?") for e in w["entities"].split("|")]:
                entity_refs.add(w["ref"])
    found = [r for r in lemma_refs if entity is None or r in entity_refs]
    for r in found:
        print(f"{r}\t{', '.join(lemma_refs[r])}\t{verses[r]}")
    print(f"{len(found)} versets / verses", file=sys.stderr)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(*sys.argv[1:3])
