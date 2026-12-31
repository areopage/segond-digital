# File format

[Français](../fr/format.md)

All tables in `data/` are TSV files: UTF-8 text, one record per line, tab-separated columns, column names on the first line, no quoting. An empty cell means "not applicable" or "not recorded".

## Conventions

- **References**: book code, chapter, verse (`MRK 1:24`). USFM codes: `MAT`, `MRK`, `LUK`, `JHN`, `ACT`, `ROM`, `1CO`, `2CO`, `GAL`, `EPH`, `PHP`, `COL`, `1TH`, `2TH`, `1TI`, `2TI`, `TIT`, `PHM`, `HEB`, `JAS`, `1PE`, `2PE`, `1JN`, `2JN`, `3JN`, `JUD`, `REV`. Verse numbering follows the Segond.
- **Lists**: several values in one cell are separated by `|`.
- **Entity identifiers**: type and code (`person:BP2740`, `place:Capernaum`). They refer to `entities.tsv`. The code is a stable label with no meaning of its own.
- **Greek words**: MACULA Greek identifiers (`n41001024008`: Mark, chapter 1, verse 24, eighth word).
- **Confidence**: `certain`, `probable`, `disputed`.

Columns whose name ends in `_fr` contain French text.

## `words/`: the text word by word

One file per book, one line per French word, in text order.

| Column | Content |
|---|---|
| `ref` | verse |
| `n` | position of the word in the verse, starting at 1 |
| `word` | the word as printed; elided forms ("qu'", "l'") are words |
| `after` | what follows the word: punctuation and spaces, each space written as `_` |
| `lemma` | French lemma; empty for the "t" in "a-t-il" and for the 29 dashes counted as words |
| `pos` | part of speech (list below) |
| `expression_start` | if the word belongs to a multi-word expression: position of its first word |
| `expression` | the expression ("quelque chose") |
| `greek_id`, `greek`, `greek_lemma`, `strong` | linked Greek word: identifier, form, lemma, Strong's number |
| `link` | kind of link: `translation` (the French word translates the Greek word), `subject` (subject pronoun, expressed in Greek by the verb ending), `auxiliary` (auxiliary of a compound tense), `relative` (relative pronoun rendering a participle: "celui qui croit") |
| `entities` | what the word refers to; a final `?` marks a probable identification |

Joining `word` and `after` (each `_` replaced by a space) gives back Segond's text exactly.

A word with no link has no Greek equivalent of its own, translates a reading other than that of the SBLGNT, or is still waiting for its link.

The doxology of Romans 16:25-27 is not in the SBLGNT: its words have the Greek lemma and Strong's number, but no form or identifier. Thirteen other verses in Segond have no Greek in the SBLGNT (for example Matthew 17:21 and Acts 8:37): their words are not linked.

### Parts of speech

| Value | Meaning | French term |
|---|---|---|
| `noun` | common noun | nom commun |
| `proper_noun` | proper noun | nom propre |
| `verb` | verb | verbe |
| `auxiliary` | auxiliary | auxiliaire |
| `adjective` | adjective | adjectif |
| `adverb` | adverb | adverbe |
| `negation` | negation | négation |
| `preposition` | preposition | préposition |
| `coordinating_conjunction` | coordinating conjunction | conjonction de coordination |
| `subordinating_conjunction` | subordinating conjunction | conjonction de subordination |
| `definite_article` | definite article | article défini |
| `indefinite_article` | indefinite article | article indéfini |
| `partitive_article` | partitive article | article partitif |
| `contracted_article` | contracted article ("du", "aux") | article contracté (« du », « aux ») |
| `possessive_determiner` | possessive determiner | déterminant possessif |
| `demonstrative_determiner` | demonstrative determiner | déterminant démonstratif |
| `indefinite_determiner` | indefinite determiner | déterminant indéfini |
| `interrogative_determiner` | interrogative determiner | déterminant interrogatif |
| `numeral` | numeral | numéral |
| `personal_pronoun` | personal pronoun | pronom personnel |
| `reflexive_pronoun` | reflexive pronoun | pronom réfléchi |
| `relative_pronoun` | relative pronoun | pronom relatif |
| `interrogative_pronoun` | interrogative pronoun | pronom interrogatif |
| `demonstrative_pronoun` | demonstrative pronoun | pronom démonstratif |
| `possessive_pronoun` | possessive pronoun | pronom possessif |
| `indefinite_pronoun` | indefinite pronoun | pronom indéfini |
| `interjection` | interjection | interjection |
| `presentative` | presentative ("voici", "voilà") | présentatif (« voici », « voilà ») |

## `verses.tsv`: the text by verse

`ref`, `text`.

## `untranslated_greek.tsv`: Greek words with no French equivalent

`ref`; `after_word`: position of the French word after which the Greek word stands (0: at the start of the verse); `greek_id`, `greek`, `greek_lemma`, `strong`; `usual_french`: the French lemma that most often renders this Greek word elsewhere. Untranslated articles are not listed.

## `entities.tsv`: persons, groups, places, objects, animals, plants

| Column | Content |
|---|---|
| `id` | identifier |
| `type` | `person`, `group`, `place`, `object`, `animal`, `plant` |
| `name_fr`, `aliases_fr` | French name and other names |
| `name_en` | English name of persons and places, if known |
| `tipnr` | identifier of the person in TIPNR (STEPBible) |
| `within` | places that contain this place, from nearest to widest |
| `description_fr` | definition of a group |
| `mentions`, `probable_mentions`, `verses` | number of labelled words, of which probable, and number of verses |

A few entities have no mention: they are used only in scenes and speeches, or the name does not appear in the text. Codes of objects, animals and plants: `Z`, `H` and `K` follow the classification of Pritz, Hope and Koops (see [Sources](../../SOURCES.md#english)); the others belong to this project.

## `scenes.tsv`: scenes in the Gospels and Acts

`from`, `to`: first and last verse; `place`; `present`: persons and groups present; `present_disputed`: disputed presence; `confidence`; `detail_fr`: further detail; `day_fr` (sabbath, Passover…) and `time_of_day_fr` (morning, day, evening, night), when the text gives them. Curly quotes (“la foule”) mark people present who have no entity.

## `speeches.tsv`: speeches

`from`, `to`, `speakers`, `addressees`, `confidence` and `kind`:

| Value | Meaning |
|---|---|
| `speech` | speech |
| `reported_speech` | speech reported by someone else |
| `scripture_quotation` | quotation of Scripture |
| `prayer` | prayer |
| `thought` | thought |
| `quoted_saying` | quoted saying |
| `hymn` | hymn |
| `letter` | letter |

## `pericopes.tsv`: passages by type in the Gospels and Acts

`from`, `to`, `type_fr`, `subtype_fr`, `title_fr`, `confidence`. A passage may belong to two types: it then has two lines.

| Type | Meaning |
|---|---|
| `miracle` | miracle |
| `parabole` | parable |
| `controverse` | controversy |
| `appel` | call |
| `envoi en mission` | sending on mission |
| `discours` | discourse |
| `annonce de la Passion` | Passion prediction |
| `apparition` | appearance |
| `vision ou songe` | vision or dream |
| `théophanie` | theophany |
| `comparution` | appearance before an authority |
| `conversion ou baptême` | conversion or baptism |
| `cantique` | canticle |
| `généalogie` | genealogy |
| `sommaire` | summary |

| Subtype | Meaning |
|---|---|
| `guérison` | healing |
| `exorcisme` | exorcism |
| `résurrection d'un mort` | raising of a dead person |
| `prodige sur la nature` | nature miracle |
| `châtiment` | punishment |
| `délivrance` | deliverance |
| `d'un ange` | of an angel |
| `du Ressuscité` | of the risen Jesus |

## `letters.tsv` and `episodes.tsv`: Epistles and Revelation

`letters.tsv` gives the setting of each book: stated author, co-senders, addressees and their place, place of writing and its confidence, situation. This is what the text says of itself, with no judgement on authenticity.

`episodes.tsv` lists the episodes reported in the letters: verses, place, people present, time relative to the letter (`past`, `present`, `planned`, `vision`), confidence, detail and note.

## `semitic_constructions.tsv` and `semitic_words.tsv`: Semitisms

Constructions: `ref`, `type_fr`, `greek_ids` (Greek words concerned), `confidence`, `note_fr`.

| Type | Meaning |
|---|---|
| `fils de` | "son of" or "child of" + noun, for belonging or character |
| `il arriva que` | "and it came to pass", opening a narrative |
| `redoublement` | a noun or participle repeats the root of the verb |
| `génitif de qualité` | an abstract noun in the genitive acts as an adjective |
| `répondre et dire` | "answer" added to "say" |
| `visage, main, bouche` | "face", "hand", "mouth" or "eyes" in a set phrase |
| `acception de personnes` | "to receive the face": to show partiality |
| `serment négatif` | "if…" as a strong negation, in an oath |
| `aucun` | "every… not" for "no…" |
| `répétition` | a repeated word that distributes or stresses |
| `en disant` | "saying" added to a verb of speech |
| `devenir en` | "become" or "be" followed by "into, for" |

Words: Greek form (`greek`), Hebrew or Aramaic word (`semitic`), language, status (`transcrit`: transcribed; `emprunt`: loanword; `nom`: name), meaning, explanation given in the text, note, and `occurrences` written as `verse!identifier`.

## `notes.tsv`: verse notes

`kind` is `text` (Segond translates a reading other than that of the SBLGNT, or departs from it) or `disputed` (disputed passage: the note sets out the competing readings).
