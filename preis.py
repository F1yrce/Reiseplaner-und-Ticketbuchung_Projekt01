from daten import PREIS_PRO_KM


def preis_berechnen(strecke, rueckflug, personen):
    preis = strecke * PREIS_PRO_KM * personen

    if rueckflug:
        preis = preis * 2

    return preis


def rabatt_berechnen(alter, personen):
    if personen >= 4:
        return 15
    else:
        if alter < 16:
            return 20
        elif alter >= 65:
            return 10
        else:
            return 0


def rabatt_anwenden(preis, rabatt_prozent):
    preis = preis - preis * rabatt_prozent / 100
    return preis


def budget_pruefen(preis, budget):
    if preis <= budget:
        return True
    else:
        return False
