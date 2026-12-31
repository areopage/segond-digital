# Segond Digital

[Français](README.md) · **English**

Segond Digital is Louis Segond's French New Testament (1910), annotated word by word. Every French word has a lemma and a part of speech. It is linked to the Greek word it translates and, where relevant, to the person, group, place, object, animal or plant it refers to.

Segond's text is unchanged: the annotation is added to it.

> **Beta version.** All 27 books have been annotated and reviewed once, but isolated errors remain. [Please report them](CONTRIBUTING.md): use will help correct them.

[Watch the introductory film (3 min 12, in French)](https://youtu.be/qqBm56bWbzE)

## Why this project

Editions that link a translation to the Greek often stop at a Strong's number placed next to a word or group of words. This leads back to a Greek term, but does not say which French word renders it exactly, what its lemma is, or who "he" is in the sentence. Fuller alignments exist mostly for English.

Segond Digital starts from the French text. You can search for *voir* ("to see") and find "vu", "verra" and "voyant", or find the verses that speak of Peter, whether he is called Simon, Cephas or "him".

## Contents

| | |
|---|---|
| Text | 27 books, 7,955 verses, 185,275 words |
| Lemmas and parts of speech | one lemma and one part of speech per word; 1,493 multi-word expressions ("d'abord", "quelque chose") |
| Alignment to the Greek (SBLGNT) | 136,359 words linked to the Greek word they translate; 7,666 subject pronouns, 4,939 auxiliaries and 774 relatives linked to the Greek verb |
| Untranslated Greek words | 9,614 |
| Referents | 30,955 words linked to 456 persons, 69 groups, 156 places, 677 objects, 42 animals and 38 plants |
| Scenes | 835 scenes in the Gospels and Acts: place, people present, time |
| Speeches | 2,229 speeches: who speaks, to whom |
| Pericopes | 494 passages by type (miracle, parable, controversy…) |
| Letters | setting of 22 books and 466 reported episodes |
| Semitisms | 763 constructions, 45 Hebrew or Aramaic words |
| Notes | 357 differences between Segond and the Greek of the SBLGNT, 40 disputed passages |

The Old Testament has not been annotated yet.

## An example

Mark 1:24: "Tu es venu pour nous perdre." ("You have come to destroy us.")

| word | lemma | part of speech | Greek | link | refers to |
|---|---|---|---|---|---|
| Tu | tu | personal pronoun | ἦλθες | subject of the verb | Jesus Christ |
| es | être | auxiliary | ἦλθες | auxiliary | |
| venu | venir | verb | ἦλθες | translation | |
| pour | pour | preposition | | | |
| nous | nous | personal pronoun | ἡμᾶς | translation | |
| perdre | perdre | verb | ἀπολέσαι | translation | |

## Download and use

Click the green **Code** button, then **Download ZIP**. The data is in the `data/` folder, as TSV tables (UTF-8 text, tab-separated columns) that a spreadsheet or a program can read.

In Excel, use **Data > From Text/CSV** and choose the UTF-8 encoding.

Two small Python programs, with nothing else to install:

```
python examples/search.py voir
python examples/search.py renier person:BP2740
python tools/check.py
```

The first searches for a lemma, the second searches for *renier* ("to deny") in the verses that speak of Peter, and the third checks the files.

Column names and most values are in English. Entity names, notes and descriptions are in French; persons and places also have an English name where one is available.

## Documentation

- [File format](docs/en/format.md)
- [Method and principles](docs/en/method.md)
- [Sources and credits](SOURCES.md#english)
- [Reporting an error](CONTRIBUTING.md#english)
- [Versions](CHANGELOG.md)

Segond Digital can also be read and searched in the [Bible Parser](https://www.bibleparser.net/) software. The data published here does not depend on it.

## Licence and citation

The data is licensed under the [Creative Commons Attribution-ShareAlike 4.0 International](LICENSE) licence (CC BY-SA 4.0). You may reuse and adapt it, including commercially, provided that you credit the source and share what you derive from it under the same licence. Louis Segond's text (1910) is in the public domain.

> *Segond Digital, Nouveau Testament. Louis Segond 1910, texte étiqueté mot à mot.* Bible Parser, 2026, version 1.0.0-beta.1. CC BY-SA 4.0.
