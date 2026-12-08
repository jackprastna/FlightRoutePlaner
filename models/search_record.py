"""Model satu catatan riwayat pencarian rute."""
from dataclasses import dataclass, field
from datetime import datetime


def transit_count(route):
    """Jumlah transit = jumlah bandara di antara asal dan tujuan."""
    return max(len(route) - 2, 0)


def route_text(route):
    return "-".join(route)


@dataclass
class SearchRecord:
    origin: str
    destination: str
    method: str                      # "BFS" atau "DFS"
    routes: list = field(default_factory=list)   # list of list kode bandara
    timestamp: str = field(
        default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def summary(self):
        if not self.routes:
            return "tidak ada jalur"
        if self.origin == self.destination:
            return "asal = tujuan (tanpa penerbangan)"
        best = self.routes[0]
        if self.method == "BFS":
            return f"{route_text(best)} | transit: {transit_count(best)}"
        return (f"{len(self.routes)} alternatif; terpendek "
                f"{route_text(best)} | transit: {transit_count(best)}")
