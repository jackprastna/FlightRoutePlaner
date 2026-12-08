"""Uji asap GUI (butuh display; jalankan dengan xvfb-run di server tanpa layar)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gui.app import FlightPlannerApp

shot = sys.argv[1] if len(sys.argv) > 1 else None
app = FlightPlannerApp()
errors = []
app.error = lambda m: (errors.append(m), app.status(m))
app.update()
def grab(name):
    app.update_idletasks(); app.update()
    if shot:
        os.system(f"import -window root {shot}/{name}.png")

# bandara
t = app.airports_tab
t.var_code.set("xyz1"); t.add()
t.var_code.set("JKT"); t.var_name.set("a"); t.var_city.set("b"); t.add()
t.var_code.set("bdo"); t.var_name.set("Bandara Bandung Simulasi"); t.var_city.set("Bandung"); t.add()
assert app.registry.search_airport("BDO") and app.graph.has_vertex("BDO")
t.update()  # belum pilih baris
t.tree.selection_set("BDO"); app.update(); t.var_city.set("Bandung Raya"); t.update()
assert app.registry.search_airport("BDO").city == "Bandung Raya"
# penerbangan
f = app.flights_tab
f.var_a.set("JKT"); f.var_b.set("SIN"); f.add()          # duplikat
f.var_a.set("BDO"); f.var_b.set("JKT"); f.add()          # baru
f.var_a.set("QQQ"); f.var_b.set("JKT"); f.add()          # tidak terdaftar
assert ("BDO", "JKT") in app.graph.edges()
# rute
r = app.route_tab
r.var_a.set("jkt"); r.var_b.set("tyo"); r.var_method.set("BFS"); r.search()
assert r.canvas.path == ["JKT", "SIN", "TYO"], r.canvas.path
r.var_a.set("SIN"); r.var_b.set("SIN"); r.search()
r.var_a.set("JKT"); r.var_b.set("PDG"); r.search()
r.var_a.set("JKT"); r.var_b.set("TYO"); r.var_method.set("DFS"); r._toggle(); r.var_max.set("x"); r.search()
r.var_max.set("3"); r.search()
assert len(r.dfs_routes) == 6 and r.listbox.size() == 6
app.notebook.select(r); grab("route_dfs")
r.listbox.selection_clear(0, "end"); r.listbox.selection_set(1); r.on_pick()
assert r.canvas.path == r.dfs_routes[1]
# riwayat
h = app.history_tab
assert len(app.history) == 4
h.save("/tmp/claude-0/shots/riwayat.txt")
assert os.path.exists("/tmp/claude-0/shots/riwayat.txt")
app.notebook.select(h); grab("history")
app.notebook.select(app.airports_tab); grab("airports")
app.notebook.select(app.flights_tab); grab("flights")
print("ERRORS:", *errors, sep="\n - ")
print("GUI OK")
app.destroy()
