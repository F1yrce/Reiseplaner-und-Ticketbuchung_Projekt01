def zahl_eingeben(text, minimum, maximum):
    while True:
        try:
            zahl = float(input(text))
            if zahl >= minimum and zahl <= maximum:
                return zahl
            else:
                print(f"Die Zahl muss zwischen {minimum} und {maximum} sein")
        except ValueError:
            print("Bitte eine Zahl eingeben")
