"""Pencarian rute: BFS (transit minimum) dan DFS iteratif (alternatif)."""
from structures.queue import Queue
from structures.stack import Stack


class RouteService:
    def __init__(self, graph):
        self.graph = graph

    def _check(self, origin, destination):
        for code in (origin, destination):
            if not self.graph.has_vertex(code):
                raise ValueError(f"Bandara {code} tidak ada di jaringan.")

    def bfs_route(self, origin, destination):
        """Rute dengan jumlah edge minimum (list kode) atau None.  O(V+E)."""
        self._check(origin, destination)
        if origin == destination:
            return [origin]
        queue = Queue()
        visited = {origin}              # Set: cegah kunjungan berulang
        parent = {origin: None}         # Dictionary: untuk rekonstruksi jalur
        queue.enqueue(origin)
        while not queue.is_empty():
            current = queue.dequeue()
            for nxt in self.graph.get_neighbors(current):
                if nxt in visited:
                    continue
                visited.add(nxt)
                parent[nxt] = current
                if nxt == destination:
                    return self._build_path(parent, nxt)
                queue.enqueue(nxt)
        return None

    @staticmethod
    def _build_path(parent, node):
        path = []
        while node is not None:
            path.append(node)
            node = parent[node]
        path.reverse()
        return path

    def dfs_routes(self, origin, destination, visited=None,
                   max_transit=None, max_results=1000):
        """Semua rute sederhana (tanpa bandara berulang) dari asal ke tujuan.

        visited     : set bandara yang tidak boleh dilewati (disalin, tidak
                      diubah). Selama penelusuran set ini juga memuat bandara
                      pada jalur aktif sehingga tidak terjadi siklus.
        max_transit : batas transit (None = tanpa batas).
        Hasil diurutkan dari jalur terpendek.  Waktu terburuk O(V!) pada graph
        padat; dibatasi max_results.  Memakai Stack eksplisit (iteratif)."""
        self._check(origin, destination)
        visited = set(visited) if visited else set()
        if origin == destination:
            return [[origin]]
        if origin in visited or destination in visited:
            return []
        max_edges = None if max_transit is None else max_transit + 1
        results = []
        path = [origin]
        visited.add(origin)
        stack = Stack()                 # frame: (bandara, indeks tetangga)
        stack.push((origin, 0))
        while not stack.is_empty() and len(results) < max_results:
            node, idx = stack.pop()
            neighbors = self.graph.get_neighbors(node)
            if idx >= len(neighbors):   # tetangga habis -> backtrack
                visited.discard(node)
                path.pop()
                continue
            stack.push((node, idx + 1))
            nxt = neighbors[idx]
            if nxt in visited:
                continue
            if nxt == destination:
                results.append(path + [nxt])
                continue
            if max_edges is not None and len(path) >= max_edges:
                continue                # tambah nxt akan melewati batas
            visited.add(nxt)
            path.append(nxt)
            stack.push((nxt, 0))
        results.sort(key=len)
        return results
