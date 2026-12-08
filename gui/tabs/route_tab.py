"""Tab pencarian rute: BFS (transit minimum) dan DFS (alternatif)."""
import tkinter as tk
from tkinter import ttk
from gui import theme
from gui.graph_canvas import NetworkCanvas
from models.search_record import SearchRecord, route_text, transit_count
from services.report import report_bfs, report_dfs


class RouteTab(ttk.Frame):
    title = "Cari Rute"

    def __init__(self, parent, app):
        super().__init__(parent, padding=12)
        self.app = app
        self.var_a, self.var_b = tk.StringVar(), tk.StringVar()
        self.var_method = tk.StringVar(value="BFS")
        self.var_max = tk.StringVar(value="3")
        self.dfs_routes = []

        left = ttk.Frame(self)
        left.pack(side="left", fill="y")
        form = ttk.LabelFrame(left, text="Pencarian rute", padding=10)
        form.pack(fill="x")
        ttk.Label(form, text="Bandara asal").grid(row=0, column=0, sticky="w")
        self.cb_a = ttk.Combobox(form, textvariable=self.var_a, width=10)
        self.cb_a.grid(row=0, column=1, padx=8, pady=3)
        ttk.Label(form, text="Bandara tujuan").grid(row=1, column=0, sticky="w")
        self.cb_b = ttk.Combobox(form, textvariable=self.var_b, width=10)
        self.cb_b.grid(row=1, column=1, padx=8, pady=3)
        ttk.Radiobutton(form, text="BFS - transit minimum", variable=self.var_method,
                        value="BFS", command=self._toggle).grid(row=2, column=0, columnspan=2, sticky="w", pady=(8, 0))
        ttk.Radiobutton(form, text="DFS - alternatif rute", variable=self.var_method,
                        value="DFS", command=self._toggle).grid(row=3, column=0, columnspan=2, sticky="w")
        ttk.Label(form, text="Maks. transit (DFS)").grid(row=4, column=0, sticky="w", pady=(6, 0))
        self.spin = ttk.Spinbox(form, from_=0, to=9, width=5, textvariable=self.var_max)
        self.spin.grid(row=4, column=1, sticky="w", padx=8, pady=(6, 0))
        ttk.Button(form, text="Cari Rute", command=self.search).grid(
            row=5, column=0, columnspan=2, sticky="we", pady=(10, 0))

        res = ttk.LabelFrame(left, text="Hasil", padding=8)
        res.pack(fill="both", expand=True, pady=(12, 0))
        self.result = tk.Text(res, width=42, height=7, wrap="word", state="disabled",
                              bg=theme.CARD, relief="flat", font=theme.FONT)
        self.result.pack(fill="x")
        ttk.Label(res, text="Alternatif DFS (klik untuk menyorot):",
                  foreground=theme.MUTED).pack(anchor="w", pady=(8, 2))
        self.listbox = tk.Listbox(res, height=6, exportselection=False, font=theme.FONT)
        self.listbox.pack(fill="both", expand=True)
        self.listbox.bind("<<ListboxSelect>>", self.on_pick)

        self.canvas = NetworkCanvas(self, app.graph)
        self.canvas.pack(side="left", fill="both", expand=True, padx=(12, 0))
        self._toggle()

    def _toggle(self):
        self.spin.state(["!disabled"] if self.var_method.get() == "DFS" else ["disabled"])

    def refresh(self):
        codes = [a.code for a in self.app.registry.list_airports()]
        self.cb_a["values"] = codes
        self.cb_b["values"] = codes
        self.canvas.draw()

    def _show(self, lines):
        self.result.config(state="normal")
        self.result.delete("1.0", "end")
        self.result.insert("end", "\n".join(lines))
        self.result.config(state="disabled")

    def search(self):
        app = self.app
        self.listbox.delete(0, "end")
        self.dfs_routes = []
        try:
            if app.registry.is_empty():
                raise ValueError("Belum ada data bandara.")
            origin = app.registry.require_airport(self.var_a.get()).code
            dest = app.registry.require_airport(self.var_b.get()).code
            if self.var_method.get() == "BFS":
                route = app.service.bfs_route(origin, dest)
                lines = report_bfs(origin, dest, route, app.registry)
                app.history.append(SearchRecord(origin, dest, "BFS", [route] if route else []))
                self.canvas.set_path(route)
            else:
                raw = self.var_max.get().strip()
                if not raw.isdigit():
                    raise ValueError("Maks. transit harus berupa bilangan bulat >= 0.")
                routes = app.service.dfs_routes(origin, dest, max_transit=int(raw))
                lines = report_dfs(origin, dest, routes, app.registry)
                if routes and origin != dest:
                    lines = [f"Ditemukan {len(routes)} alternatif rute, urut dari transit "
                             f"tersedikit. Pilih pada daftar di bawah untuk menyorot jalurnya."]
                app.history.append(SearchRecord(origin, dest, "DFS", routes))
                self.dfs_routes = routes
                for r in routes:
                    self.listbox.insert("end", f"{route_text(r)}  (transit {transit_count(r)})")
                if routes:
                    self.listbox.selection_set(0)
                self.canvas.set_path(routes[0] if routes else None)
        except ValueError as err:
            return app.error(str(err))
        self._show(lines)
        app.history_tab.refresh()
        app.status(f"Pencarian {self.var_method.get()} {origin} -> {dest} dicatat di riwayat.")

    def on_pick(self, _event=None):
        sel = self.listbox.curselection()
        if sel:
            self.canvas.set_path(self.dfs_routes[sel[0]])
