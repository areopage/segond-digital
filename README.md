# Segond Digital

**Français** · [English](README.en.md)

La Segond Digital est le Nouveau Testament de Louis Segond (1910) annoté mot à mot. Chaque mot français reçoit son lemme et sa catégorie ; il est relié au mot grec qu'il traduit et, s'il y a lieu, à la personne, au groupe, au lieu, à l'objet, à l'animal ou à la plante qu'il désigne.

Le texte de Segond n'est pas modifié : l'annotation s'y ajoute.

> **Version bêta.** Les 27 livres sont annotés et ont été relus une première fois, mais des erreurs isolées subsistent. [Signalez-les](CONTRIBUTING.md) : l'usage permettra de les corriger.

[Voir le film de présentation (3 min 12)](https://youtu.be/qqBm56bWbzE)

## Pourquoi ce projet

Les éditions qui relient une traduction au grec se limitent souvent à un numéro Strong posé à côté d'un mot ou d'un groupe de mots. On retrouve ainsi un terme grec, mais on ne sait ni quel mot français le rend exactement, ni quel est son lemme, ni de qui parle « il » dans la phrase. Les alignements plus complets existent surtout en anglais.

La Segond Digital part du texte français. On peut chercher *voir* et trouver « vu », « verra » et « voyant » ; ou chercher les versets qui parlent de Pierre, qu'il y soit nommé Simon, Céphas ou « lui ».

## Contenu

| | |
|---|---|
| Texte | 27 livres, 7 955 versets, 185 275 mots |
| Lemmes et catégories | un lemme et une catégorie par mot ; 1 493 expressions (« d'abord », « quelque chose ») |
| Alignement sur le grec (SBLGNT) | 136 359 mots reliés au mot grec qu'ils traduisent ; 7 666 pronoms sujets, 4 939 auxiliaires et 774 relatifs reliés au verbe grec |
| Mots grecs non traduits | 9 614 |
| Référents | 30 955 mots rattachés à 456 personnes, 69 groupes, 156 lieux, 677 objets, 42 animaux et 38 plantes |
| Scènes | 835 scènes des Évangiles et des Actes : lieu, présents, moment |
| Paroles | 2 229 paroles : qui parle, à qui |
| Péricopes | 494 passages typés (miracle, parabole, controverse…) |
| Lettres | cadre de 22 livres et 466 épisodes rapportés |
| Sémitismes | 763 tournures, 45 mots hébreux ou araméens |
| Notes | 357 écarts entre Segond et le grec du SBLGNT, 40 passages discutés |

L'Ancien Testament n'est pas encore annoté.

## Un exemple

Marc 1,24 : « Tu es venu pour nous perdre. »

| mot | lemme | catégorie | grec | lien | désigne |
|---|---|---|---|---|---|
| Tu | tu | pronom personnel | ἦλθες | sujet du verbe | Jésus-Christ |
| es | être | auxiliaire | ἦλθες | auxiliaire | |
| venu | venir | verbe | ἦλθες | traduction | |
| pour | pour | préposition | | | |
| nous | nous | pronom personnel | ἡμᾶς | traduction | |
| perdre | perdre | verbe | ἀπολέσαι | traduction | |

## Télécharger et utiliser

Bouton vert **Code**, puis **Download ZIP**. Les données sont dans le dossier `data/` : des tableaux au format TSV (texte UTF-8, colonnes séparées par des tabulations), lisibles par un tableur ou par un programme.

Dans Excel, passez par **Données > À partir d'un fichier texte/CSV** et choisissez l'encodage UTF-8.

Deux petits programmes en Python, sans rien d'autre à installer :

```
python examples/search.py voir
python examples/search.py renier person:BP2740
python tools/check.py
```

Le premier cherche un lemme, le deuxième cherche *renier* dans les versets qui parlent de Pierre, le troisième vérifie les fichiers.

## Documentation

- [Format des fichiers](docs/fr/format.md)
- [Méthode et principes](docs/fr/methode.md)
- [Sources et crédits](SOURCES.md)
- [Signaler une erreur](CONTRIBUTING.md)
- [Versions](CHANGELOG.md)

La Segond Digital peut aussi se lire et s'interroger dans le logiciel [Bible Parser](https://www.bibleparser.net/). Les données publiées ici s'utilisent sans lui.

## Licence et citation

Les données sont placées sous licence [Creative Commons Attribution – Partage dans les mêmes conditions 4.0 International](LICENSE) (CC BY-SA 4.0). Vous pouvez les réutiliser et les adapter, y compris à des fins commerciales, à condition de citer la source et de diffuser sous la même licence ce que vous en tirez. Le texte de Louis Segond (1910) est dans le domaine public.

> *Segond Digital, Nouveau Testament. Louis Segond 1910, texte étiqueté mot à mot.* Bible Parser, 2026, version 1.0.0-beta.1. Licence CC BY-SA 4.0.
