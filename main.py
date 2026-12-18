from daten import ROUTEN
from eingabe import ja_nein_frage, ort_waehlen, zahl_eingeben
from preis import budget_pruefen, preis_berechnen, rabatt_anwenden, rabatt_berechnen
from suche import fluege_suchen, umsteigen_suchen

buchungen = []

# Liste aller Orte aus den Routen erstellen(ohne doppelte)
orte = []
for route in ROUTEN:
    for ort in [route["von"], route["nach"]]:
        if ort not in orte:
            orte.append(ort)


# Hauptmenü: läuft, bis der Benutzer 4 wählt
while True:
    print("\n================================")
    print(f"|{'REISEPLANER'.center(30)}|")
    print("================================")
    print("  1: Reise planen")
    print("  2: Routen anzeigen")
    print("  3: Meine Buchungen")
    print("  4: Beenden")
    print("--------------------------------")

    wahl = input("Auswahl: ")

    if wahl == "1":
        # Start wählen, mit x zurück zum Menü
        start = ort_waehlen("Von wo fliegst du? (x = abbrechen) ", orte)
        if start == "x":
            print("Abgebrochen")
            continue

        ziel = ort_waehlen("Wohin willst du? (x = abbrechen) ", orte)
        while ziel == start:
            print("Start und Ziel dürfen nicht gleich sein.")
            ziel = ort_waehlen("Wohin willst du? (x = abbrechen) ", orte)
        if ziel == "x":
            print("Abgebrochen")
            continue

        fluege = fluege_suchen(ROUTEN, start, ziel)
        if len(fluege) > 0:
            flug = fluege[0]
            print(f"Direktflug: {flug['von']} -> {flug['nach']} ({flug['km']} km)")
        else:
            verbindungen = umsteigen_suchen(ROUTEN, start, ziel)
            if len(verbindungen) == 0:
                print("Leider gibt es keinen Flug für diese Strecke.")
                continue
            flug = verbindungen[0]
            print(
                f"Mit Umsteigen: {flug['von']} -> {flug['umstieg']} -> {flug['nach']} ({flug['km']} km)"
            )

        rueckflug = ja_nein_frage("Mit Rückflug? (j/n, x = abbrechen) ")
        if rueckflug == "x":
            print("Abgebrochen")
            continue
        personen = zahl_eingeben("Wie viele Personen? (x = abbrechen) ", 1, 9)
        if personen == "x":
            print("Abgebrochen")
            continue
        personen = int(personen)
        alter = zahl_eingeben("Wie alt bist du? (x = abbrechen) ", 0, 120)
        if alter == "x":
            print("Abgebrochen")
            continue
        budget = zahl_eingeben("Dein Budget in CHF? (x = abbrechen) ", 1, 1000000)
        if budget == "x":
            print("Abgebrochen")
            continue
        # Preis berechnen und Rabatt abziehen
        preis = preis_berechnen(flug["km"], rueckflug, personen)
        rabatt = rabatt_berechnen(alter, personen)
        preis = round(rabatt_anwenden(preis, rabatt), 2)
        print(f"Preis: {preis} CHF (Rabatt: {rabatt} %)")

        # Budget prüfen
        if budget_pruefen(preis, budget):
            print("Passt in dein Budget.")
        else:
            print(f"Zu teuer, dir fehlen {round(preis - budget, 2)} CHF.")
            continue

        # Buchung in Buchungen speichern
        buchen = ja_nein_frage("Jetzt buchen? (j/n, x = abbrechen) ")
        if buchen == "x" or not buchen:
            print("Nicht gebucht")
        else:
            buchungen.append({"von": start, "nach": ziel, "preis": preis})
            print("Gebucht!")
    elif wahl == "2":
        print("\n============== VERFÜGBARE ROUTEN ==============")
        print(f"  {'Start':<13}    {'Ziel':<20} {'Distanz':>7}")
        print("  " + "-" * 45)
        for route in ROUTEN:
            print(f"  {route['von']:<13} -> {route['nach']:<20} {route['km']:>4} km")
        print("===============================================")

    elif wahl == "3":
        print("\n=========== MEINE BUCHUNGEN ===========")
        if len(buchungen) == 0:
            print("  Noch keine Buchungen vorhanden.")
        else:
            for buchung in buchungen:
                print(
                    f"  {buchung['von']:<13} -> {buchung['nach']:<13} {buchung['preis']:>6.2f} CHF"
                )
        print("=======================================")
    elif wahl == "4":
        print("Auf Wiedersehen!")
        break
    else:
        print("Ungültige Eingabe, bitte 1 bis 4 wählen")
