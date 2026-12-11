from daten import PREIS_PRO_KM


def preis_berechnen(strecke, rueckflug, personen):
    preis = strecke * PREIS_PRO_KM * personen

    if rueckflug:
        preis = preis * 2

    return preis
