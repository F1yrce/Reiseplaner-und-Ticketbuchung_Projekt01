from daten import ROUTEN


def fluege_suchen(routen, start, ziel):
    gefundene_fluege = []

    for route in routen:
        if route["von"] == start and route["nach"] == ziel:
            gefundene_fluege.append(route)

    return gefundene_fluege
