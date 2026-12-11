# Reiseplaner und Ticketbuchung

Ein Python-Programm für das Terminal. Der Benutzer wählt Abflugort, Ziel, Hin- oder Hin- und Rückflug, Personenanzahl, Alter und Budget. Das Programm sucht eine passende Flugverbindung, berechnet den Preis inklusive Rabatt und prüft, ob das Budget reicht. Liegt der Preis im Budget, kann der Benutzer buchen und seine Buchungen später im Menü anschauen.

Schulprojekt, Komplexitätsstufe 6.

## Team
- Noah: <Zuständigkeit, noch zu setzen>
- Lukas: <Zuständigkeit, noch zu setzen>

## Team
- Lukas: preis.py, suche.py
- Noah: eingabe.py, main.py
- Zusammen: daten.py

## Starten
python main.py

## Dateien
- `main.py`: Hauptprogramm mit Menü
- `daten.py`: Flugrouten, Preis pro km, Buchungen
- `eingabe.py`: Eingaben mit Kontrolle
- `preis.py`: Preis, Rabatt, Budget
- `suche.py`: Flugsuche (direkt und mit Umsteigen)

## Voraussetzungen
- Python 3.x
- VS Code mit der Python-Extension

## Starten
python reiseplaner.py

## Menü
1. Reise planen
2. Routen anzeigen
3. Meine Buchungen
4. Beenden

## Wie das Programm funktioniert
- Die Flugrouten sind selbst erfunden und im Programm gespeichert (Liste mit Dictionaries).
- Der Preis wird aus der Strecke in km und einem festen Preis pro km berechnet.
- Rabatte: Gruppe ab 4 Personen 15 %, unter 16 Jahren 20 %, ab 65 Jahren 10 %.
- Gibt es keinen Direktflug, sucht das Programm eine Verbindung mit Umsteigen.
- Alle Eingaben werden kontrolliert (falsche Eingaben werden wiederholt).
- Buchungen werden gespeichert, solange das Programm läuft.

## Dateien
- `reiseplaner.py`: Hauptprogramm mit Menü und Funktionen
- `README.md`: diese Beschreibung

## Stand
- [ ] Menü
- [ ] Direktflug suchen
- [ ] Preis und Rabatt berechnen
- [ ] Budget prüfen
- [ ] Buchung speichern und anzeigen
- [ ] Umsteigeverbindung

## Git

```bash
git pull                     # neuesten Stand vom Partner holen
git status                   # anzeigen, was geändert wurde
git add .                    # alle Änderungen hinzufügen
git commit -m "Beschreibung" # Stand mit kurzer Beschreibung speichern
git push                     # hochladen
```