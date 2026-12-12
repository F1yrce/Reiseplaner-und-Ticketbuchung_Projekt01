# Reiseplaner und Ticketbuchung

Ein Python-Programm für das Terminal. Der Benutzer wählt Abflugort, Ziel, Hin- oder Hin- und Rückflug, Personenanzahl, Alter und Budget. Das Programm sucht einen Flug, berechnet den Preis inklusive Rabatt und prüft, ob das Budget reicht. Danach kann man buchen und die Buchungen im Menü anschauen.

Schulprojekt, Komplexitätsstufe 6.

## Team
- Noah: eingabe.py, main.py
- Lukas: preis.py, suche.py
- Zusammen: daten.py
- README ist von Claude erstellt worden.

## Voraussetzungen
- Python 3.12
- VS Code mit der Python-Extension

## Starten
```bash
python main.py
```

## Menü
1. Reise planen
2. Routen anzeigen
3. Meine Buchungen
4. Beenden

## Dateien
- `main.py`: Hauptprogramm mit Menü und Buchungen
- `daten.py`: Flugrouten und Preis pro km
- `eingabe.py`: Eingaben mit Kontrolle
- `preis.py`: Preis, Rabatt, Budget
- `suche.py`: Flugsuche

## Wie das Programm funktioniert
- Die Flugrouten sind selbst erfunden und als Liste mit Dictionaries gespeichert.
- Der Preis wird aus der Strecke in km und einem festen Preis pro km berechnet.
- Rabatte: ab 4 Personen 15 %, unter 16 Jahren 20 %, ab 65 Jahren 10 %.
- Falsche Eingaben werden abgefangen und nochmals abgefragt.
- Bei falsch geschriebenen Orten (z. B. Zuerich) schlägt das Programm den richtigen Ort vor.
- Mit x kann man die Reiseplanung jederzeit abbrechen.
- Buchungen bleiben gespeichert, solange das Programm läuft.

## Stand
- [x] Menü
- [x] Direktflug suchen
- [x] Preis und Rabatt berechnen
- [x] Budget prüfen
- [x] Buchung speichern und anzeigen
- [ ] Umsteigeverbindung








