"""Tab riwayat pencarian (Single Linked List) dan penyimpanan ke file (Anggota 3)."""
from tkinter import ttk, filedialog
from gui import theme


class HistoryTab(ttk.Frame):
    title = "Riwayat"

    def __init__(self, parent, app):
        super().__init__(parent, padding=12)
        self.app = app
        bar = ttk.Frame(self)
        bar.pack(fill="x")
        ttk.Button(bar, text="Simpan ke File...", command=self.save).pack(side="left")
        self.empty_label = ttk.Label(self, text="Riwayat pencarian masih kosong.",
                                     foreground=theme.MUTED)
        self.empty_label.pack(anchor="w", pady=(10, 0))
        cols = (("no", "No", 40), ("time", "Waktu", 150), ("method", "Metode", 70),
                ("origin", "Asal", 60), ("dest", "Tujuan", 60), ("result", "Hasil", 420))
        self.tree = ttk.Treeview(self, columns=[c[0] for c in cols], show="headings", height=16)
        for key, text, w in cols:
            self.tree.heading(key, text=text)
            self.tree.column(key, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True, pady=(8, 0))

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        records = self.app.history.records()
        for i, r in enumerate(records, start=1):
            self.tree.insert("", "end", values=(i, r.timestamp, r.method,
                                                r.origin, r.destination, r.summary()))
        if records:
            self.empty_label.pack_forget()
        else:
            self.empty_label.pack(anchor="w", pady=(10, 0), before=self.tree)

    def save(self, path=None):
        try:
            if len(self.app.history) == 0:
                raise ValueError("Riwayat kosong, tidak ada yang disimpan.")
            path = path or filedialog.asksaveasfilename(
                parent=self, defaultextension=".txt", initialfile="riwayat_pencarian.txt",
                filetypes=[("Teks", "*.txt")])
            if not path:
                return
            count = self.app.history.save_to_file(path)
        except ValueError as err:
            return self.app.error(str(err))
        self.app.status(f"{count} catatan disimpan ke {path}")
