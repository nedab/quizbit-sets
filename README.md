# quizbit-sets – Community-Fragen-Sets für QuizBit

Öffentliche Sammlung von Fragen-Sets für die Android-App **QuizBit** (GPL-3.0, https://github.com/nedab/quizbit).

- Jedes Set ist eine **CSV-Datei** in `sets/` – **mind. 10 Fragen, gerne 20–30** (Karteikasten-System lebt von größeren Sets; übers Repo sind auch mehrere QR-Codes kein Problem, die Anzahl steht im Index).
- `sets/index.json` listet alle Sets – inkl. **Anzahl der QR-Codes**, die das Set für den Offline-Transfer (Handy zu Handy) braucht.
- In der App: Menü → „🌐 Fragen-Sets online laden“ (nur nach deiner Zustimmung, lädt die Liste von GitHub).

## Dateinamen-Schema (seit 2026-11-29)

```
<thema>__q<qr>__v<version>__<niveau>.csv
z. B.  dsgvo__q2__v2__b1.csv      (DSGVO, 2 QR-Codes, Version 2, Niveau B1)
       vokabeln__q2__v1__a1.csv     (Vokabeln, 2 QR-Codes, Version 1, Niveau A1)
```

- `thema` – Thema als Slug, **ohne** Sprachpräfix (Sprache/Kategorie steht im Ordner + Index-Feld `lang`)
- `qN` – Anzahl QR-Codes für Offline-Transfer (wird automatisch berechnet, als Measurement im Namen sichtbar)
- `vN` – Inhalts-Version: bei jeder inhaltlichen Änderung hochzählen (alte/neue Sets unterscheidbar)
- `niveau` – A1/A2/B1/B2 (CEFR-artig) bzw. Schulstufe; steht auch als `level` im Index

Die Felder landen automatisch in `sets/index.json` (`version`, `level`, `qr`, `lang`). Alte Namen ohne Suffix bleiben gültig (Defaults v1).

## Format (CSV)

```csv
Set;Thema;Frage;Opt1|Opt2|Opt3;Richtige Antwort
"Mein Set";"Allgemein";"Was ist 7*8?";"54|56|63";56
```

- Trennzeichen `;`, Text in Anführungszeichen, Optionen mit `|` getrennt, Antwort = Text oder Nummer (1–3).
- Mathe mit `$…$` (z. B. `$\frac{1}{2} \cdot 10$`), Mal-Zeichen ist `*`.
- **Chemische Formeln** ebenso: `$H_2O$` wird als H₂O gerendert, `$CO_2$` als CO₂, Reaktionen mit `$\rightarrow$` (z. B. `$H_2 + Cl_2 \rightarrow 2 HCl$`).
- Max. 3 Optionen pro Frage.

## Beitragen

Siehe [CONTRIBUTING.md](CONTRIBUTING.md): Set als CSV in `sets/` legen, `python3 scripts/update-index.py` ausführen, PR stellen.

Aktuell: 5 Sets Deutsch, 5 Sets Englisch, 5 Sets Ukrainisch (DaZ A1 für Jugendliche – deutsches Stichwort als Frage, ukrainische Übersetzungen als Optionen; Themen nach Goethe-A1-Inventar: Вітання, Школа, Їжа, Покупки, Дорога).
