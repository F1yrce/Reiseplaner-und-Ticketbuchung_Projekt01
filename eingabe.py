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


def ort_waehlen(text, orte):
    while True:
        ort = input(text)
        if ort in orte:
            return ort
        else:
            print("Diesen Ort gibt es nicht. Bitte nochmals eingeben")
