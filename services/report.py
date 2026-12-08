"""Laporan hasil pencarian rute."""
from models.search_record import transit_count, route_text

DISCLAIMER = "Catatan: data rute adalah simulasi, bukan jadwal penerbangan aktual."


def format_route(route, registry):
    names = []
    for code in route:
        airport = registry.search_airport(code)
        names.append(f"{code} ({airport.city})" if airport else code)
    return " -> ".join(names)


def report_bfs(origin, destination, route, registry):
    if origin == destination:
        return [f"Asal dan tujuan sama ({origin}); tidak perlu penerbangan."]
    if route is None:
        return [f"Tidak ada jalur dari {origin} ke {destination}.",
                "Tambahkan penerbangan langsung agar kedua bandara terhubung."]
    return [f"Rute minimum transit : {route_text(route)}",
            f"Detail               : {format_route(route, registry)}",
            f"Jumlah penerbangan   : {len(route) - 1}",
            f"Jumlah transit       : {transit_count(route)}"]


def report_dfs(origin, destination, routes, registry, shown=5):
    if origin == destination:
        return [f"Asal dan tujuan sama ({origin}); tidak perlu penerbangan."]
    if not routes:
        return [f"Tidak ada alternatif rute dari {origin} ke {destination} "
                f"(dengan batas yang diberikan)."]
    lines = [f"Ditemukan {len(routes)} alternatif rute "
             f"(ditampilkan maks. {shown}, urut dari transit tersedikit):"]
    for i, r in enumerate(routes[:shown], start=1):
        lines.append(f"  {i}. {route_text(r)}  (transit: {transit_count(r)})")
    return lines
