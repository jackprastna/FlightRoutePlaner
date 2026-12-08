"""Tab data bandara: tampil, tambah, ubah (Anggota 1)."""
import tkinter as tk
from tkinter import ttk
from gui import theme


class AirportsTab(ttk.Frame):
    title = "Bandara"

    def __init__(self, parent, app):
        super().__init__(parent, padding=12)
        self.app = app
        self.var_code, self.var_name, self.var_city = (tk.StringVar() for _ in range(3))

        form = ttk.LabelFrame(self, text="Data bandara", padding=10)
        form.pack(fill="x")
        for i, (label, var) in enumerate((("Kode (3 huruf)", self.var_code),
                                          ("Nama bandara", self.var_name),
                                          ("Kota", self.var_city))):
            ttk.Label(form, text=label).grid(row=0, column=i * 2, sticky="w", padx=(0, 6))
            e = ttk.Entry(form, textvariable=var, width=14 if i == 0 else 28)
            e.grid(row=0, column=i * 2 + 1, padx=(0, 14))
            if i == 0:
                self.entry_code = e
        bar = ttk.Frame(form)
        bar.grid(row=1, column=0, columnspan=6, sticky="w", pady=(10, 0))
        ttk.Button(bar, text="Tambah", command=self.add).pack(side="left")
        ttk.Button(bar, text="Simpan Perubahan", command=self.update).pack(side="left", padx=6)
        ttk.Button(bar, text="Kosongkan Form", command=self.clear_form).pack(side="left")
        ttk.Label(form, text="Untuk mengubah: pilih baris pada tabel, edit nama/kota, lalu Simpan Perubahan.",
                  foreground=theme.MUTED).grid(row=2, column=0, columnspan=6, sticky="w", pady=(8, 0))

        cols = (("code", "Kode", 70), ("name", "Nama Bandara", 260),
                ("city", "Kota", 150), ("links", "Penerbangan Langsung", 300))
        self.tree = ttk.Treeview(self, columns=[c[0] for c in cols], show="headings", height=14)
        for key, text, width in cols:
            self.tree.heading(key, text=text)
            self.tree.column(key, width=width, anchor="w")
        self.tree.pack(fill="both", expand=True, pady=(12, 0))
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for a in self.app.registry.list_airports():
            links = ", ".join(self.app.graph.get_neighbors(a.code)) or "-"
            self.tree.insert("", "end", iid=a.code, values=(a.code, a.name, a.city, links))

    def on_select(self, _event=None):
        sel = self.tree.selection()
        if not sel:
            return
        a = self.app.registry.search_airport(sel[0])
        self.var_code.set(a.code)
        self.var_name.set(a.name)
        self.var_city.set(a.city)
        self.entry_code.state(["readonly"])

    def clear_form(self):
        self.entry_code.state(["!readonly"])
        self.tree.selection_remove(self.tree.selection())
        for v in (self.var_code, self.var_name, self.var_city):
            v.set("")

    def add(self):
        try:
            a = self.app.registry.add_airport(self.var_code.get(), self.var_name.get(),
                                              self.var_city.get())
        except ValueError as err:
            return self.app.error(str(err))
        self.app.graph.add_vertex(a.code)
        self.clear_form()
        self.app.refresh_all()
        self.app.status(f"Bandara {a.code} ditambahkan.")

    def update(self):
        if "readonly" not in self.entry_code.state():
            return self.app.error("Pilih bandara pada tabel terlebih dahulu.")
        try:
            a = self.app.registry.update_airport(self.var_code.get(), self.var_name.get(),
                                                 self.var_city.get())
        except ValueError as err:
            return self.app.error(str(err))
        self.app.refresh_all()
        self.tree.selection_set(a.code)
        self.app.status(f"Data bandara {a.code} diperbarui.")
