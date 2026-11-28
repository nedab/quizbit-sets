# Beitragen zu quizbit-sets

Danke! So geht's:

1. **Repo forken** und Branch anlegen: `sets/mein-thema.csv`
2. **CSV nach Format** (siehe README): Set-Name, Thema, Frage, 3 Optionen (`|`-getrennt), richtige Antwort (Text oder 1–3). Genau **10 Fragen** pro Set.
3. **Index neu bauen:** `python3 scripts/update-index.py` (rechnet u. a. die QR-Code-Anzahl pro Set).
4. **PR stellen** – kurz beschreiben (Sprache, Niveau, Thema).

## Regeln
- Nur eigene Inhalte oder freie Lizenzen (CC BY-SA / gemeinfrei). Keine urheberrechtlich geschützten Prüfungsfragen kopieren.
- Keine Formeln in CSV-Zellen (Beginn mit `= + - @`), keine personenbezogenen Daten.
- Niveau: A1–B1, alltagsnah (besonders für DaZ/jugendliche Geflüchtete: Einkaufen, Schule, Behörden, Verkehr, Wohnen).
- Dateiname: `lang-thema.csv` (z. B. `de-mathe.csv`, `uk-daz-essen.csv`).
