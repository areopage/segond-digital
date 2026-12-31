"""Contrôle les fichiers de data/ (aucune dépendance). / Checks the files in data/ (no dependency).

    python tools/check.py
"""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
LINKS = {"", "translation", "subject", "auxiliary", "relative"}


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def main():
    errors = []
    verses = {v["ref"]: v["text"] for v in read(DATA / "verses.tsv")}
    entities = {e["id"]: e for e in read(DATA / "entities.tsv")}
    rebuilt, links, mentions, lemmas, words = {}, Counter(), Counter(), set(), 0
    expressions = set()
    for path in sorted((DATA / "words").glob("*.tsv")):
        for w in read(path):
            words += 1
            rebuilt[w["ref"]] = rebuilt.get(w["ref"], "") + w["word"] + w["after"].replace("_", " ")
            links[w["link"]] += 1
            lemmas.add(w["lemma"])
            if w["expression_start"]:
                expressions.add(w["expression"])
            if w["link"] not in LINKS or bool(w["link"]) != bool(w["strong"]):
                errors.append(f"link: {w['ref']} {w['n']}")
            for e in filter(None, w["entities"].split("|")):
                e = e.rstrip("?")
                mentions[e] += 1
                if e not in entities:
                    errors.append(f"entity: {w['ref']} {w['n']} {e}")
    if list(rebuilt) != list(verses):
        errors.append("verses: order or list differs")
    errors += [f"text: {r}" for r in verses if rebuilt.get(r, "").strip() != verses[r]]
    errors += [f"count: {i}" for i, e in entities.items() if int(e["mentions"]) != mentions[i]]
    order = {r: i for i, r in enumerate(verses)}
    for name in ("scenes", "speeches", "pericopes", "episodes"):
        for r in read(DATA / f"{name}.tsv"):
            if r["from"] not in order or r["to"] not in order or order[r["from"]] > order[r["to"]]:
                errors.append(f"{name}: {r['from']} - {r['to']}")
    for name in ("scenes", "speeches", "letters", "episodes"):
        for r in read(DATA / f"{name}.tsv"):
            for cell in r.values():
                for i in re.findall(r"(?:person|group|place):[^|]+", cell or ""):
                    if i not in entities:
                        errors.append(f"{name}: {i}")
    print(f"{len(verses)} verses, {words} words, {len(lemmas - {''})} lemmas, {len(expressions)} expressions, "
          f"{len(entities)} entities, {sum(mentions.values())} mentions")
    print(dict(links))
    print("OK" if not errors else "\n".join(errors[:50]))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
