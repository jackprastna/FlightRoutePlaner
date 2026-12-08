"""Data awal simulasi (fiktif; bukan jadwal penerbangan aktual)."""

AIRPORTS = [
    ("JKT", "Bandara Jakarta Simulasi", "Jakarta"),
    ("SIN", "Bandara Singapura Simulasi", "Singapura"),
    ("KUL", "Bandara Kuala Lumpur Simulasi", "Kuala Lumpur"),
    ("TYO", "Bandara Tokyo Simulasi", "Tokyo"),
    ("BKK", "Bandara Bangkok Simulasi", "Bangkok"),
    ("HKG", "Bandara Hong Kong Simulasi", "Hong Kong"),
    ("MNL", "Bandara Manila Simulasi", "Manila"),
    ("SEL", "Bandara Seoul Simulasi", "Seoul"),
    ("DPS", "Bandara Bali Simulasi", "Denpasar"),
    ("SYD", "Bandara Sydney Simulasi", "Sydney"),
    ("PDG", "Bandara Padang Simulasi", "Padang"),   # sengaja terisolasi
]

FLIGHTS = [
    ("JKT", "SIN"), ("JKT", "KUL"), ("JKT", "DPS"),
    ("SIN", "TYO"), ("SIN", "BKK"), ("SIN", "SYD"),
    ("KUL", "BKK"), ("KUL", "HKG"),
    ("BKK", "HKG"), ("HKG", "TYO"), ("HKG", "MNL"),
    ("TYO", "SEL"), ("SEL", "MNL"), ("DPS", "SYD"),
]


def load_sample_data(registry, graph):
    for code, name, city in AIRPORTS:
        registry.add_airport(code, name, city)
        graph.add_vertex(code)
    for a, b in FLIGHTS:
        graph.add_flight(a, b)
