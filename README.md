# Reiseplaner und Ticketbuchung

Ein Python-Programm für das Terminal. Man wählt Abflugort, Ziel, Rückflug, Anzahl Personen, Alter und Budget. Das Programm sucht den günstigsten Flug, berechnet den Preis mit Rabatt und prüft, ob das Budget reicht. Danach kann man buchen und die Buchungen im Menü anschauen.

Schulprojekt, Komplexitätsstufe 6, Klasse 5IP26b.

## Team
- Noah: eingabe.py, main.py
- Lukas: preis.py, suche.py
- Zusammen: daten.py

## Voraussetzungen
- Python 3.12
- Weitere Pakete braucht es nicht

## Programm starten
1. Auf GitHub auf «Code» und dann auf «Download ZIP» klicken und die Datei entpacken
2. Den entpackten Ordner in VS Code öffnen
3. Im Terminal eingeben:

```bash
python main.py
```

Alle Python-Dateien müssen im gleichen Ordner bleiben.

## Menü
1. Reise planen
2. Routen anzeigen
3. Meine Buchungen
4. Beenden

## Beispiel zum Testen
Menü `1`, dann `Zürich`, `Sydney`, `n`, `1`, `30`, `5000`, `j`

Ergebnis: Flug über Singapur, 2493.0 CHF, Gebucht!

## Dateien
- `main.py`: Hauptprogramm mit Menü und Buchungen
- `daten.py`: Flugrouten und Preis pro km
- `eingabe.py`: Eingaben mit Kontrolle
- `preis.py`: Preis, Rabatt und Budget
- `suche.py`: Direktflüge, Umsteigen und günstigster Flug

## Gut zu wissen
- Der Preis wird aus der Strecke und einem festen Preis pro km berechnet.
- Rabatte: ab 4 Personen 15 %, unter 16 Jahren 20 %, ab 65 Jahren 10 %.
- Falsche Eingaben werden abgefangen und nochmals abgefragt.
- Bei `Zuerich` oder `paris` schlägt das Programm den richtigen Ort vor.
- Mit `x` kann man die Reiseplanung abbrechen.
- Buchungen bleiben nur gespeichert, solange das Programm läuft.

## Einsatz von KI
Claude und ChatGPT haben uns geholfen.

Von Claude:
- 359 der 374 Flugrouten in `daten.py`
- Code-Vorschläge und Ergänzungen in `eingabe.py` und `main.py`
- Text in diesem README

Von ChatGPT:
- Ergänzungen in `suche.py`

Die genaue Liste steht in unserer Dokumentation.