from daten import ROUTEN

buchungen = []

while True:
    print("\n=== Reiseplaner ===")
    print("1 Reise planen")
    print("2 Routen anzeigen")
    print("3 Meine Buchungen")
    print("4 Beenden")

    wahl = input("Auswahl: ")

    if wahl == "1":
        print("kommt noch")
    elif wahl == "2":
        for route in ROUTEN:
            print(f"{route['von']} -> {route['nach']}({route['km']} km)")
    elif wahl == "3":
        if len(buchungen) == 0:
            print("Noch keine Buchungen")
        else:
            for buchung in buchungen:
                print(f"{buchung['von']} -> {buchung['nach']}: {buchung['preis']} CHF")
    elif wahl == "4":
        print("Auf Wiedersehen!")
        break
    else:
        print("Ungültige Eingabe, bitte 1 bis 4 wählen")
