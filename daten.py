PREIS_PRO_KM = 0.15  # Preis in CHF.

# Preis pro Kilometer in CHF (fest, wird nicht vom Benutzer eingegeben)
PREIS_PRO_KM = 0.15

# Alle Flugrouten (selbst erfunden). Jede Route ist ein Dictionary.
ROUTEN = [
    # Direktflüge ab Zürich
    {"von": "Zürich", "nach": "Paris", "km": 485},
    {"von": "Zürich", "nach": "Frankfurt", "km": 305},
    {"von": "Zürich", "nach": "Moskau", "km": 2194},
    {"von": "Zürich", "nach": "Dubai", "km": 4761},
    {"von": "Zürich", "nach": "Nairobi", "km": 6066},
    {"von": "Zürich", "nach": "New York", "km": 6325},
    {"von": "Zürich", "nach": "Kapstadt", "km": 9093},
    {"von": "Zürich", "nach": "Shanghai", "km": 9011},
    {"von": "Zürich", "nach": "Rio De Janeiro", "km": 9340},
    {"von": "Zürich", "nach": "Los Angeles", "km": 9534},
    {"von": "Zürich", "nach": "Tokyo", "km": 9579},
    # Anschlussflüge (für Umsteigen)
    {"von": "Dubai", "nach": "Sydney", "km": 12040},
    {"von": "Dubai", "nach": "Auckland", "km": 14200},
    {"von": "New York", "nach": "Honolulu", "km": 7980},
    # Nicht erreichbar ab Zürich (für «keine Verbindung»)
    {"von": "Bangkok", "nach": "Bali", "km": 2390},
]
