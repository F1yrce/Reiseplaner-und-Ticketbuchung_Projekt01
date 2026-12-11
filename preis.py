from daten import PREIS_PRO_KM


def preis_berechnen(strecke, rückflug, personen):
    preis = strecke * PREIS_PRO_KM * personen

    if rückflug:
        preis = preis * 2

    return preis
