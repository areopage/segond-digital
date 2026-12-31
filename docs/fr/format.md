# Format des fichiers

[English](../en/format.md)

Tous les tableaux de `data/` sont au format TSV : texte UTF-8, une ligne par enregistrement, colonnes séparées par des tabulations, noms des colonnes sur la première ligne, aucun guillemet de protection. Une cellule vide signifie « sans objet » ou « non renseigné ».

## Conventions

- **Références** : code du livre, chapitre, verset (`MRK 1:24`). Codes USFM : `MAT`, `MRK`, `LUK`, `JHN`, `ACT`, `ROM`, `1CO`, `2CO`, `GAL`, `EPH`, `PHP`, `COL`, `1TH`, `2TH`, `1TI`, `2TI`, `TIT`, `PHM`, `HEB`, `JAS`, `1PE`, `2PE`, `1JN`, `2JN`, `3JN`, `JUD`, `REV`. Le découpage en versets est celui de la Segond.
- **Listes** : plusieurs valeurs dans une cellule sont séparées par `|`.
- **Identifiants des fiches** : type et code (`person:BP2740`, `place:Capernaum`). Ils renvoient à `entities.tsv`. Le code est une étiquette stable, sans signification propre.
- **Mots grecs** : identifiants de MACULA Greek (`n41001024008` : Marc, chapitre 1, verset 24, huitième mot).
- **Degrés** (`confidence`) : `certain` (sûr), `probable`, `disputed` (discuté).

## `words/` : le texte mot à mot

Un fichier par livre, une ligne par mot français, dans l'ordre du texte.

| Colonne | Contenu |
|---|---|
| `ref` | verset |
| `n` | rang du mot dans le verset, à partir de 1 |
| `word` | mot, tel qu'il est imprimé ; les formes élidées (« qu' », « l' ») sont des mots |
| `after` | ce qui suit le mot : ponctuation et espaces, chaque espace étant noté `_` |
| `lemma` | lemme français ; vide pour le « t » de « a-t-il » et pour les 29 tirets comptés comme des mots |
| `pos` | catégorie (liste ci-dessous) |
| `expression_start` | si le mot appartient à une expression : rang de son premier mot |
| `expression` | l'expression (« quelque chose ») |
| `greek_id`, `greek`, `greek_lemma`, `strong` | mot grec relié : identifiant, forme, lemme, numéro Strong |
| `link` | nature du lien : `translation` (le mot français traduit le mot grec), `subject` (pronom sujet, exprimé en grec par la terminaison du verbe), `auxiliary` (auxiliaire d'un temps composé), `relative` (relatif qui rend un participe : « celui qui croit ») |
| `entities` | ce que le mot désigne ; `?` à la fin d'un identifiant marque une identification probable |

En joignant `word` et `after` (chaque `_` remplacé par une espace), on retrouve exactement le texte de Segond.

Un mot sans lien n'a pas d'équivalent propre en grec, traduit une autre leçon que celle du SBLGNT, ou attend encore son lien.

La doxologie de Romains 16,25-27 est absente du SBLGNT : ses mots portent le lemme et le numéro Strong grecs, sans forme ni identifiant. Treize autres versets de Segond n'ont pas de grec dans le SBLGNT (par exemple Matthieu 17,21 et Actes 8,37) : leurs mots ne sont pas reliés.

### Catégories

| Valeur | Catégorie |
|---|---|
| `noun` | nom commun |
| `proper_noun` | nom propre |
| `verb` | verbe |
| `auxiliary` | auxiliaire |
| `adjective` | adjectif |
| `adverb` | adverbe |
| `negation` | négation |
| `preposition` | préposition |
| `coordinating_conjunction` | conjonction de coordination |
| `subordinating_conjunction` | conjonction de subordination |
| `definite_article` | article défini |
| `indefinite_article` | article indéfini |
| `partitive_article` | article partitif |
| `contracted_article` | article contracté (« du », « aux ») |
| `possessive_determiner` | déterminant possessif |
| `demonstrative_determiner` | déterminant démonstratif |
| `indefinite_determiner` | déterminant indéfini |
| `interrogative_determiner` | déterminant interrogatif |
| `numeral` | numéral |
| `personal_pronoun` | pronom personnel |
| `reflexive_pronoun` | pronom réfléchi |
| `relative_pronoun` | pronom relatif |
| `interrogative_pronoun` | pronom interrogatif |
| `demonstrative_pronoun` | pronom démonstratif |
| `possessive_pronoun` | pronom possessif |
| `indefinite_pronoun` | pronom indéfini |
| `interjection` | interjection |
| `presentative` | présentatif (« voici », « voilà ») |

## `verses.tsv` : le texte par verset

`ref`, `text`.

## `untranslated_greek.tsv` : mots grecs sans équivalent français

`ref` ; `after_word` : rang du mot français après lequel se place le mot grec (0 : en tête du verset) ; `greek_id`, `greek`, `greek_lemma`, `strong` ; `usual_french` : lemme français qui rend le plus souvent ce mot grec ailleurs. Les articles non traduits ne sont pas relevés.

## `entities.tsv` : personnes, groupes, lieux, objets, animaux, plantes

| Colonne | Contenu |
|---|---|
| `id` | identifiant |
| `type` | `person`, `group`, `place`, `object`, `animal`, `plant` |
| `name_fr`, `aliases_fr` | nom et autres noms |
| `name_en` | nom anglais des personnes et des lieux, s'il est connu |
| `tipnr` | identifiant de la personne dans TIPNR (STEPBible) |
| `within` | lieux qui contiennent ce lieu, du plus proche au plus large |
| `description_fr` | définition d'un groupe |
| `mentions`, `probable_mentions`, `verses` | nombre de mots étiquetés, dont probables, et nombre de versets |

Quelques fiches n'ont aucune mention : elles ne servent que dans les scènes et les paroles, ou le nom n'apparaît pas dans le texte. Codes des objets, animaux et plantes : `Z`, `H` et `K` suivent le classement de Pritz, Hope et Koops (voir [Sources](../../SOURCES.md)) ; les autres sont propres au projet.

## `scenes.tsv` : scènes des Évangiles et des Actes

`from`, `to` : premier et dernier verset ; `place` ; `present` : personnes et groupes présents ; `present_disputed` : présence discutée ; `confidence` ; `detail_fr` : précision ; `day_fr` (sabbat, Pâque…) et `time_of_day_fr` (matin, jour, soir, nuit), quand le texte les donne. Des guillemets anglais (“la foule”) signalent des présents sans fiche.

## `speeches.tsv` : paroles

`from`, `to`, `speakers` (qui parle), `addressees` (à qui), `confidence` et `kind` :

| Valeur | Sorte |
|---|---|
| `speech` | parole |
| `reported_speech` | parole rapportée par quelqu'un d'autre |
| `scripture_quotation` | citation de l'Écriture |
| `prayer` | prière |
| `thought` | pensée |
| `quoted_saying` | formule citée |
| `hymn` | hymne |
| `letter` | lettre |

## `pericopes.tsv` : passages typés des Évangiles et des Actes

`from`, `to`, `type_fr`, `subtype_fr`, `title_fr`, `confidence`. Un passage peut relever de deux types : il occupe alors deux lignes. Types : miracle, parabole, controverse, appel, envoi en mission, discours, annonce de la Passion, apparition, vision ou songe, théophanie, comparution, conversion ou baptême, cantique, généalogie, sommaire.

## `letters.tsv` et `episodes.tsv` : épîtres et Apocalypse

`letters.tsv` donne le cadre de chaque livre : auteur déclaré (`stated_authors`), coexpéditeurs, destinataires et leur lieu, lieu d'écriture et son degré, situation. C'est ce que le texte dit de lui-même, sans jugement sur son authenticité.

`episodes.tsv` relève les épisodes que les lettres rapportent : versets, lieu, présents, moment par rapport à la lettre (`past`, `present`, `planned`, `vision`), degré, précision et note.

## `semitic_constructions.tsv` et `semitic_words.tsv` : sémitismes

Tournures : `ref`, `type_fr`, `greek_ids` (mots grecs concernés), `confidence`, `note_fr`. Types : fils de, il arriva que, redoublement, génitif de qualité, répondre et dire, visage, main, bouche, acception de personnes, serment négatif, aucun, répétition, en disant, devenir en.

Mots : forme grecque (`greek`), mot hébreu ou araméen (`semitic`), langue, statut (transcrit, emprunté, nom), sens, explication donnée par le texte, note, et `occurrences` sous la forme `verset!identifiant`.

## `notes.tsv` : notes de verset

`kind` vaut `text` (Segond traduit une autre leçon que celle du SBLGNT, ou s'en écarte) ou `disputed` (passage discuté : la note expose les lectures en présence).
