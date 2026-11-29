# Sets teilen & beitragen – Anleitung

Danke, dass du mithilfst! So landet dein Set in der App (alles ohne Konto, nur GitHub-PR):

## Schnellstart
1. **Repo forken** (oben rechts „Fork") und Branch anlegen: `git checkout -b mein-set`
2. **CSV anlegen** in der passenden Kategorie, z. B. `sets/hobbys/de-mein-hobby.csv`
   (neue Unterkategorie = neuer Ordner, z. B. `sets/sprachen/englisch/`)
3. **Format** (Semikolon-getrennt, alles in Anführungszeichen):
   ```csv
   Set;Thema;Frage;Opt1|Opt2|Opt3;Richtige Antwort
   "Mein Hobby";"Hobbys";"Wie viele Spieler hat eine Elf?";"9|10|11";11
   ```
   - **Mind. 10 Fragen pro Set, gerne 20–30** (das Level-System lebt von größeren Sets)
   - max. 3 Optionen, richtige Antwort als Text oder Nummer (1–3)
   - Mathe/Chemie mit `$…$`: `$H_2O$` → H₂O, `$\\frac{1}{2} \\cdot 10$`, `$\\rightarrow$` für Pfeile; Mal-Zeichen ist `*`
   - Datei-Name: `lang-thema.csv` (z. B. `de-fussball.csv`, `uk-daz-essen.csv`)
4. **Index neu bauen:** `python3 scripts/update-index.py` (rechnet u. a. die QR-Code-Anzahl pro Set)
5. **Commit + Push + Pull Request** – kurz beschreiben (Sprache, Niveau, Thema)

Der Index (`sets/index.json`) wird zusätzlich automatisch per CI aktualisiert, wenn CSVs auf `main` landen.

## Regeln
- Nur eigene Inhalte oder freie Lizenzen (CC BY-SA / gemeinfrei). **Keine urheberrechtlich geschützten Prüfungsfragen kopieren.**
- Keine Formeln am Zellenanfang (`= + - @`), keine personenbezogenen Daten, keine Links in Fragen.
- **Fairness-Regel:** Antwortmöglichkeiten sollen **gleich lang/gleich plausibel** sein – nie die längste Option als richtig
  (sonst ist die Antwort erratbar). `python3 scripts/check_fairness.py` prüft das (CI läuft mit).
- Niveau A1–B1, alltagsnah – besonders willkommen für DaZ (Geflüchtete/Jugendliche): Einkaufen, Schule, Behörden, Verkehr, Wohnen, Gesundheit.
- Set-Name **ohne** Sprachpräfix (z. B. „Fußball“, nicht „Deutsch: Fußball“) – Sprache/Kategorie stehen im Index.

## Wie Nutzer:innen dein Set finden
In der App: Menü → „🌐 Mehr Fragen …“ → Quelle „QuizBit Community (GitHub)“ → Kategorie → Set → Herunterladen
(oder ganze Quelle geordnet nachladen). QR-Code-Anzahl pro Set steht im Index und in der App.
