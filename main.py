"""KELOMPOK 12 - Flight Route Planner (Python CLI, data simulasi)."""
from structures.graph import FlightGraph
from services.airport_registry import AirportRegistry
from services.route_service import RouteService
from services.search_history import SearchHistory
from services.seed_data import load_sample_data
from services.report import report_bfs, report_dfs, DISCLAIMER
from models.search_record import SearchRecord


class Cancel(Exception):
    """Dilempar saat pengguna mengetik 'b' / 'kembali'."""


def ask(prompt):
    value = input(prompt).strip()
    if value.lower() in ("b", "kembali"):
        raise Cancel
    return value


def show_airports(registry, graph):
    if registry.is_empty():
        print("Belum ada data bandara.")
        return
    print(f"{'KODE':<6}{'NAMA BANDARA':<34}{'KOTA':<16}{'RUTE LANGSUNG'}")
    for a in registry.list_airports():
        nb = ", ".join(graph.get_neighbors(a.code)) or "-"
        print(f"{a.code:<6}{a.name:<34}{a.city:<16}{nb}")
    print(f"Total: {len(registry)} bandara, {graph.edge_count()} penerbangan langsung.")


def add_airport(registry, graph):
    code = ask("Kode bandara (3 huruf): ")
    name = ask("Nama bandara: ")
    city = ask("Kota: ")
    airport = registry.add_airport(code, name, city)
    graph.add_vertex(airport.code)
    print(f"[OK] Bandara ditambahkan: {airport}")


def update_airport(registry, graph):
    airport = registry.require_airport(ask("Kode bandara yang diubah: "))
    print(f"Data saat ini: {airport}")
    name = ask("Nama baru (Enter = tetap): ")
    city = ask("Kota baru (Enter = tetap): ")
    registry.update_airport(airport.code, name, city)
    print(f"[OK] Data diperbarui: {airport}")


def add_flight(registry, graph):
    a = registry.require_airport(ask("Bandara asal  : ")).code
    b = registry.require_airport(ask("Bandara tujuan: ")).code
    if graph.add_flight(a, b):
        print(f"[OK] Penerbangan langsung {a} <-> {b} ditambahkan.")
    else:
        print(f"[!] Penerbangan {a} <-> {b} sudah ada.")


def read_pair(registry):
    if registry.is_empty():
        raise ValueError("Belum ada data bandara.")
    origin = registry.require_airport(ask("Bandara asal  : ")).code
    dest = registry.require_airport(ask("Bandara tujuan: ")).code
    return origin, dest


def search_bfs(registry, graph, service, history):
    origin, dest = read_pair(registry)
    route = service.bfs_route(origin, dest)
    for line in report_bfs(origin, dest, route, registry):
        print(line)
    history.append(SearchRecord(origin, dest, "BFS", [route] if route else []))


def search_dfs(registry, graph, service, history):
    origin, dest = read_pair(registry)
    raw = ask("Batas maksimal transit (Enter = 3): ")
    if raw == "":
        limit = 3
    elif raw.isdigit():
        limit = int(raw)
    else:
        raise ValueError("Batas transit harus berupa bilangan bulat >= 0.")
    routes = service.dfs_routes(origin, dest, max_transit=limit)
    for line in report_dfs(origin, dest, routes, registry):
        print(line)
    history.append(SearchRecord(origin, dest, "DFS", routes))


def save_history(history):
    path = ask("Nama file (Enter = riwayat_pencarian.txt): ") or "riwayat_pencarian.txt"
    count = history.save_to_file(path)
    print(f"[OK] {count} catatan disimpan ke {path}")


MENU = """
=========== FLIGHT ROUTE PLANNER (data simulasi) ===========
 1. Tampilkan daftar bandara
 2. Tambah bandara
 3. Ubah data bandara
 4. Tambah penerbangan langsung
 5. Cari rute transit minimum (BFS)
 6. Cari alternatif rute (DFS)
 7. Tampilkan riwayat pencarian
 8. Simpan riwayat ke file
 0. Keluar
 (ketik 'b' pada isian mana pun untuk kembali ke menu)
"""


def main():
    registry, graph, history = AirportRegistry(), FlightGraph(), SearchHistory()
    load_sample_data(registry, graph)
    service = RouteService(graph)
    actions = {
        "1": lambda: show_airports(registry, graph),
        "2": lambda: add_airport(registry, graph),
        "3": lambda: update_airport(registry, graph),
        "4": lambda: add_flight(registry, graph),
        "5": lambda: search_bfs(registry, graph, service, history),
        "6": lambda: search_dfs(registry, graph, service, history),
        "7": history.display,
        "8": lambda: save_history(history),
    }
    print(DISCLAIMER)
    while True:
        print(MENU)
        try:
            choice = input("Pilih menu: ").strip()
            if choice == "0":
                print("Terima kasih. Program selesai.")
                break
            action = actions.get(choice)
            if action is None:
                print("[!] Menu tidak dikenal. Pilih 0-8.")
                continue
            action()
        except Cancel:
            print("Dibatalkan, kembali ke menu.")
        except ValueError as err:
            print(f"[!] {err}")
        except (EOFError, KeyboardInterrupt):
            print("\nProgram dihentikan.")
            break


if __name__ == "__main__":
    main()
