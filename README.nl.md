# Human-Centered Explainable Anomaly Detection for Smart Manufacturing in Industry 5.0: Theories, Applications and Case Studies

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

Redacteur · Kim Phuc Tran  
Springer · 2026 · Springer Series in Reliability Engineering

[Boek bij Springer](https://link.springer.com/book/10.1007/978-3-032-13657-2) · [Experiment starten](https://kimphuctran.github.io/explainable-anomaly-detection/?lang=nl) · [Pythonmodel](lab.py) · [Oefeningen](EXERCISES.md) · [BibTeX](book.bib)

## Is de motor defect of alleen zwaarder belast?

Temperatuur en trillingen hangen beide af van de motorbelasting. Beoordeel elke meting ten opzichte van een vaste referentie en houd daarna rekening met de werkelijke belasting. Elk gekwadrateerd residu draagt bij aan de alarmscore.

[![Voorbeeld van het experiment met de standaardinstellingen](preview.webp)](https://kimphuctran.github.io/explainable-anomaly-detection/?lang=nl)

Bij hoge belasting daalt de score van 60,56 naar 0,10 punten als het model rekening houdt met de belasting. Bij de gemengde meting stijgt de score van 2,44 naar 10,25 punten.

Vergelijk de hoge belasting met het gemengde geval. Welk kanaal draagt de meeste punten bij? Welke extra waarneming zou helpen om de oorzaak te achterhalen?

## Het voorbeeld reproduceren

[Download het practicum](https://github.com/kimphuctran/explainable-anomaly-detection/archive/refs/heads/master.zip), pak het archief uit en open een terminal in de map met `lab.py`. Gebruik Python 3.10 of hoger. Het model gebruikt alleen de standaardbibliotheek.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Open `index.html` om offline te werken. Kies **Vergelijking vastzetten**, verplaats een schuifregelaar en vergelijk de nieuwe balken met de zwarte streepjes. Onder **Deze instellingen in Python reproduceren** vind je de opdracht voor de gekozen waarden. Het CSV-bestand bevat de onafgeronde resultaten.

Voer in de hoofdmap van de repository `python tools/build.py` uit om alle instellingen opnieuw door te rekenen en `index.html` opnieuw op te bouwen. Het script leest de [boekgegevens](book.json) en voert voor elke instelling `lab.py` uit.

## Boekgegevens

ISBN gedrukt boek 978-3-032-13656-5 · ISBN e-boek 978-3-032-13657-2 · [DOI 10.1007/978-3-032-13657-2](https://doi.org/10.1007/978-3-032-13657-2)

De naamsvermelding heeft betrekking op het boek. Dit zelfstandige lesvoorbeeld gebruikt gesimuleerde gegevens. Het bevat geen tekst of onderzoeksresultaten uit de hoofdstukken.

[Alle practica](https://kimphuctran.github.io/book-labs/?lang=nl) · [Boeken en conferentiebundels](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
