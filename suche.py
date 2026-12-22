def fluege_suchen(routen, start, ziel):
    gefundene_fluege = []

    for route in routen:
        if route["von"] == start and route["nach"] == ziel:
            gefundene_fluege.append(route)

    return gefundene_fluege


def umsteigen_suchen(routen, start, ziel):
    gefundene_fluege = []

    for flug1 in routen:
        if flug1["von"] == start:
            for flug2 in routen:
                if flug2["von"] == flug1["nach"] and flug2["nach"] == ziel:
                    gesamt_km = flug1["km"] + flug2["km"]

                    gefundene_fluege.append(
                        {
                            "von": start,
                            "umstieg": flug1["nach"],
                            "nach": ziel,
                            "km": gesamt_km,
                        }
                    )

    return gefundene_fluege


def guenstigsten_flug_suchen(routen, start, ziel):
    direktfluege = fluege_suchen(routen, start, ziel)
    umsteigefluege = umsteigen_suchen(routen, start, ziel)

    alle_fluege = direktfluege + umsteigefluege

    if len(alle_fluege) == 0:
        return None

    guenstigster_flug = alle_fluege[0]

    for flug in alle_fluege:
        if flug["km"] < guenstigster_flug["km"]:
            guenstigster_flug = flug

    return guenstigster_flug
