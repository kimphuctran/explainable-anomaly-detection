# Human-Centered Explainable Anomaly Detection for Smart Manufacturing in Industry 5.0: Theories, Applications and Case Studies

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

Sous la direction de · Kim Phuc Tran  
Springer · 2026 · Springer Series in Reliability Engineering

[Fiche de l’ouvrage chez Springer](https://link.springer.com/book/10.1007/978-3-032-13657-2) · [Lancer l’expérience](https://kimphuctran.github.io/explainable-anomaly-detection/?lang=fr) · [Modèle Python](lab.py) · [Exercices](EXERCISES.md) · [BibTeX](book.bib)

## Le moteur est-il défectueux ou simplement plus sollicité ?

La température et les vibrations dépendent toutes deux de la charge du moteur. Évaluez chaque relevé par rapport à une référence fixe, puis tenez compte de la charge réelle. Chaque résidu au carré contribue au score d’alerte.

[![Aperçu de l’expérience avec les réglages initiaux](preview.webp)](https://kimphuctran.github.io/explainable-anomaly-detection/?lang=fr)

Pour le relevé à forte charge, la prise en compte de la charge ramène le score de 60,56 à 0,10 point. Pour le relevé mixte, le score passe de 2,44 à 10,25 points.

Comparez le cas à forte charge et le cas mixte. Repérez la voie qui contribue le plus au score. Quelle observation supplémentaire vous aiderait à identifier la cause ?

## Reproduire l’exemple

[Téléchargez l’atelier](https://github.com/kimphuctran/explainable-anomaly-detection/archive/refs/heads/master.zip), décompressez l’archive et ouvrez un terminal dans le dossier contenant `lab.py`. Utilisez Python 3.10 ou une version ultérieure. Le modèle repose uniquement sur la bibliothèque standard.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Pour travailler hors ligne, ouvrez `index.html`. Choisissez **Fixer la référence**, déplacez un curseur et comparez les nouvelles barres aux traits noirs. Le volet **Reproduire cette configuration en Python** indique la commande correspondant aux valeurs choisies. Le fichier CSV conserve les résultats sans arrondi.

Pour recalculer toutes les configurations et reconstruire `index.html`, lancez `python tools/build.py` à la racine du dépôt. Le script lit les [données bibliographiques](book.json) et exécute `lab.py` pour chaque configuration.

## Notice bibliographique

ISBN imprimé 978-3-032-13656-5 · ISBN numérique 978-3-032-13657-2 · [DOI 10.1007/978-3-032-13657-2](https://doi.org/10.1007/978-3-032-13657-2)

Les noms indiqués sont ceux des responsables de l’ouvrage. Cet exemple pédagogique indépendant utilise des données simulées. Il ne reproduit ni le texte du livre ni les résultats de ses chapitres.

[Tous les ateliers](https://kimphuctran.github.io/book-labs/?lang=fr) · [Livres et actes de conférences](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
