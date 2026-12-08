"""Tab penerbangan langsung: tambah hubungan antarbandara (Anggota 2)."""
import tkinter as tk
from tkinter import ttk
from gui.graph_canvas import NetworkCanvas


class FlightsTab(ttk.Frame):
    title = "Penerbangan"

    def __init__(self, parent, app):
        super().__init__(parent, padding=12)
        self.app = app
        self.var_a, self.var_b = tk.StringVar(), tk.StringVar()

        left = ttk.Frame(self)
        left.pack(side="left", fill="y")
        form = ttk.LabelFrame(left, text="Tambah penerbangan langsung (dua arah)", padding=10)
        form.pack(fill="x")
        ttk.Label(form, text="Bandara asal").grid(row=0, column=0, sticky="w")
        self.cb_a = ttk.Combobox(form, textvariable=self.var_a, width=10)
        self.cb_a.grid(row=0, column=1, padx=8, pady=3)
        ttk.Label(form, text="Bandara tujuan").grid(row=1, column=0, sticky="w")
        self.cb_b = ttk.Combobox(form, textvariable=self.var_b, width=10)
        self.cb_b.grid(row=1, column=1, padx=8, pady=3)
        ttk.Button(form, text="Tambah Penerbangan", command=self.add).grid(
            row=2, column=0, columnspan=2, pady=(8, 0), sticky="we")

        self.tree = ttk.Treeview(left, columns=("no", "a", "b"), show="headings", height=14)
        for key, text, w in (("no", "No", 40), ("a", "Bandara A", 90), ("b", "Bandara B", 90)):
            self.tree.heading(key, text=text)
            self.tree.column(key, width=w, anchor="center")
        self.tree.pack(fill="y", expand=True, pady=(12, 0))

        self.canvas = NetworkCanvas(self, app.graph)
        self.canvas.pack(side="left", fill="both", expand=True, padx=(12, 0))

    def refresh(self):
        codes = [a.code for a in self.app.registry.list_airports()]
        self.cb_a["values"] = codes
        self.cb_b["values"] = codes
        self.tree.delete(*self.tree.get_children())
        for i, (a, b) in enumerate(self.app.graph.edges(), start=1):
            self.tree.insert("", "end", values=(i, a, b))
        self.canvas.draw()

    def add(self):
        try:
            a = self.app.registry.require_airport(self.var_a.get()).code
            b = self.app.registry.require_airport(self.var_b.get()).code
            created = self.app.graph.add_flight(a, b)
        except ValueError as err:
            return self.app.error(str(err))
        if not created:
            return self.app.error(f"Penerbangan {a} <-> {b} sudah ada.")
        self.app.refresh_all()
        self.app.status(f"Penerbangan langsung {a} <-> {b} ditambahkan.")
