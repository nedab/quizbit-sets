# quizbit-sets – Community-Fragen-Sets für QuizBit

Öffentliche Sammlung von Fragen-Sets für die Android-App **QuizBit** (GPL-3.0, https://github.com/nedab/quizbit).

- Jedes Set ist eine **CSV-Datei** in `sets/` – **mind. 10 Fragen, gerne 20–30** (Karteikasten-System lebt von größeren Sets; übers Repo sind auch mehrere QR-Codes kein Problem, die Anzahl steht im Index).
- `sets/index.json` listet alle Sets – inkl. **Anzahl der QR-Codes**, die das Set für den Offline-Transfer (Handy zu Handy) braucht.
- In der App: Menü → „🌐 Fragen-Sets online laden“ (nur nach deiner Zustimmung, lädt die Liste von GitHub).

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
