import unittest
from structures.graph import FlightGraph
from structures.stack import Stack
from structures.queue import Queue
from structures.linked_list import SingleLinkedList
from services.airport_registry import AirportRegistry
from services.route_service import RouteService
from services.search_history import SearchHistory
from services.seed_data import load_sample_data
from models.search_record import SearchRecord


def setup():
    r, g = AirportRegistry(), FlightGraph()
    load_sample_data(r, g)
    return r, g, RouteService(g)


class T(unittest.TestCase):
    def test_structures(self):
        s = Stack(); s.push(1); s.push(2)
        self.assertEqual((s.peek(), s.pop(), s.pop()), (2, 2, 1))
        with self.assertRaises(IndexError): s.pop()
        q = Queue(); q.enqueue("a"); q.enqueue("b")
        self.assertEqual((q.front(), q.rear(), q.dequeue(), q.dequeue()), ("a", "b", "a", "b"))
        with self.assertRaises(IndexError): q.dequeue()
        l = SingleLinkedList(); l.append(1); l.append(2); l.prepend(0)
        self.assertEqual(l.to_list(), [0, 1, 2]); l.delete_first()
        self.assertEqual((l.to_list(), len(l)), ([1, 2], 2))

    def test_registry(self):
        r, _, _ = setup()
        self.assertIsNone(r.search_airport("ZZZ"))
        self.assertEqual(r.search_airport(" jkt ").code, "JKT")
        for bad in ("JK", "JKT1", "12A", "", "JK T"):
            with self.assertRaises(ValueError): r.add_airport(bad, "x", "y")
        with self.assertRaises(ValueError): r.add_airport("JKT", "x", "y")
        r.update_airport("JKT", city="Jakarta Raya")
        self.assertEqual(r.search_airport("JKT").city, "Jakarta Raya")
        self.assertGreaterEqual(len(r), 8)

    def test_bfs_minimum(self):
        _, _, s = setup()
        self.assertEqual(s.bfs_route("JKT", "TYO"), ["JKT", "SIN", "TYO"])
        self.assertEqual(s.bfs_route("JKT", "JKT"), ["JKT"])
        self.assertIsNone(s.bfs_route("JKT", "PDG"))
        # semua rute DFS tidak boleh lebih pendek dari BFS
        best = len(s.bfs_route("JKT", "MNL"))
        self.assertTrue(all(len(x) >= best for x in s.dfs_routes("JKT", "MNL")))
        self.assertEqual(len(s.bfs_route("JKT", "MNL")), min(len(x) for x in s.dfs_routes("JKT", "MNL")))

    def test_dfs(self):
        _, g, s = setup()
        routes = s.dfs_routes("JKT", "TYO")
        self.assertIn(["JKT", "SIN", "TYO"], routes)
        for p in routes:
            self.assertEqual(len(p), len(set(p)))       # tanpa siklus
            for a, b in zip(p, p[1:]): self.assertIn(b, g.get_neighbors(a))
        self.assertEqual(s.dfs_routes("JKT", "TYO", max_transit=1), [["JKT", "SIN", "TYO"]])
        self.assertEqual(s.dfs_routes("JKT", "PDG"), [])
        blocked = {"SIN"}
        self.assertTrue(all("SIN" not in p for p in s.dfs_routes("JKT", "TYO", visited=blocked)))
        self.assertEqual(blocked, {"SIN"})              # input tidak dimutasi

    def test_graph(self):
        g = FlightGraph(); g.add_vertex("AAA"); g.add_vertex("BBB")
        self.assertTrue(g.add_flight("AAA", "BBB"))
        self.assertFalse(g.add_flight("BBB", "AAA"))
        self.assertEqual(g.edge_count(), 1)
        with self.assertRaises(ValueError): g.add_flight("AAA", "AAA")
        with self.assertRaises(ValueError): g.add_flight("AAA", "CCC")

    def test_history(self):
        h = SearchHistory()
        with self.assertRaises(ValueError): h.save_to_file("x.txt")
        h.append(SearchRecord("JKT", "TYO", "BFS", [["JKT", "SIN", "TYO"]]))
        h.append(SearchRecord("JKT", "PDG", "BFS", []))
        self.assertEqual(len(h), 2)
        self.assertIn("tidak ada jalur", h.lines()[1])

if __name__ == "__main__":
    unittest.main()
