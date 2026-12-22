# Fragt so lange nach einer Zahl, bis sie gültig ist.
# Buchstaben werden mit try/except abgefangen,
# zu kleine oder zu grosse Zahlen mit if.
# Mit x kann man abbrechen, dann wird "x" zurückgegeben.
# Gibt die gültige Zahl zurück.
def zahl_eingeben(text, minimum, maximum, geldbetrag=False):
    while True:
        eingabe = input(text).strip().lower()

        if eingabe == "x":
            return "x"

        try:
            if geldbetrag:
                zahl = float(eingabe.replace(",", "."))

                if zahl != round(zahl, 2):
                    print("Bitte maximal zwei Nachkommastellen eingeben.")
                    continue
            else:
                zahl = int(eingabe)

        except ValueError:
            if geldbetrag:
                print("Bitte einen gültigen Betrag eingeben.")
            else:
                print("Bitte eine ganze Zahl eingeben.")
            continue

        if minimum <= zahl <= maximum:
            return zahl
        else:
            print(f"Die Zahl muss zwischen {minimum} und {maximum} sein.")


# Fragt so lange nach einem Ort, bis er in der Liste "orte" vorkommt.
# Bei zuerich oder ZÜRICH wird der richtige Ort vorgeschlagen.
# Mit x kann man abbrechen, dann wird "x" zurückgegeben.
# Gibt den Ort zurück.
def ort_waehlen(text, orte):
    while True:
        ort = input(text)
        vorschlag = ort.lower().replace("ue", "ü").title()
        if ort == "x":
            return "x"
        elif ort in orte:
            return ort
        elif vorschlag in orte:
            antwort = ja_nein_frage(f"Meintest du {vorschlag}? (j/n, x = abbrechen) ")
            if antwort == "x":
                return "x"
            elif antwort:
                return vorschlag
        else:
            print("Diesen Ort gibt es nicht. Bitte nochmals eingeben")


# Fragt so lange, bis j oder n eingegeben wird.
# Gibt True bei j und False bei n zurück.
# Mit x kann man abbrechen, dann wird "x" zurückgegeben.
def ja_nein_frage(text):
    while True:
        antwort = input(text)
        if antwort == "x":
            return "x"
        elif antwort == "j":
            return True
        elif antwort == "n":
            return False
        else:
            print("Bitte j oder n eingeben")
