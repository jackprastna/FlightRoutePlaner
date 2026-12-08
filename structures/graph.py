"""Graph tak berbobot dengan adjacency list.
Asumsi: penerbangan langsung berlaku dua arah (undirected)."""


class FlightGraph:
    def __init__(self):
        self._adj = {}          # Dictionary: kode -> list tetangga
        self._edges = set()     # Set frozenset({a, b}) agar tidak ada duplikat

    def add_vertex(self, code):        # O(1)
        self._adj.setdefault(code, [])

    def has_vertex(self, code):        # O(1)
        return code in self._adj

    def add_flight(self, origin, destination):   # O(1)
        """Tambah penerbangan langsung. True jika baru, False jika sudah ada."""
        if origin == destination:
            raise ValueError("Bandara asal dan tujuan penerbangan tidak boleh sama.")
        for code in (origin, destination):
            if code not in self._adj:
                raise ValueError(f"Bandara {code} belum ada di jaringan.")
        key = frozenset((origin, destination))
        if key in self._edges:
            return False
        self._edges.add(key)
        self._adj[origin].append(destination)
        self._adj[destination].append(origin)
        return True

    def get_neighbors(self, code):     # O(1) + salinan O(deg)
        return list(self._adj.get(code, []))

    def edges(self):
        """Daftar penerbangan unik sebagai tuple (a, b) terurut abjad."""
        return sorted(tuple(sorted(e)) for e in self._edges)

    def vertices(self):
        return list(self._adj)

    def vertex_count(self):
        return len(self._adj)

    def edge_count(self):
        return len(self._edges)
