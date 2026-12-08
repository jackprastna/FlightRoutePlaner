"""Kanvas visualisasi jaringan penerbangan (vertex = bandara, edge = penerbangan)."""
import math
import tkinter as tk
from gui import theme


class NetworkCanvas(tk.Canvas):
    RADIUS = 19

    def __init__(self, parent, graph, **kw):
        super().__init__(parent, bg=theme.CARD, highlightthickness=1,
                         highlightbackground=theme.EDGE, **kw)
        self.graph = graph
        self.path = []
        self.bind("<Configure>", lambda e: self.draw())

    def set_path(self, path):
        self.path = list(path or [])
        self.draw()

    def _positions(self, codes):
        w, h = max(self.winfo_width(), 200), max(self.winfo_height(), 200)
        cx, cy = w / 2, h / 2
        r = min(w, h) / 2 - self.RADIUS - 24
        n = max(len(codes), 1)
        return {c: (cx + r * math.cos(2 * math.pi * i / n - math.pi / 2),
                    cy + r * math.sin(2 * math.pi * i / n - math.pi / 2))
                for i, c in enumerate(codes)}

    def draw(self):
        self.delete("all")
        codes = self.graph.vertices()
        if not codes:
            self.create_text(self.winfo_width() / 2, self.winfo_height() / 2,
                             text="Belum ada bandara", fill=theme.MUTED, font=theme.FONT)
            return
        pos = self._positions(codes)
        on_path = set(zip(self.path, self.path[1:])) | set(zip(self.path[1:], self.path))
        for a, b in self.graph.edges():
            (x1, y1), (x2, y2) = pos[a], pos[b]
            hot = (a, b) in on_path
            self.create_line(x1, y1, x2, y2, fill=theme.ACCENT if hot else theme.EDGE,
                             width=4 if hot else 1.5)
        r = self.RADIUS
        for c in codes:
            x, y = pos[c]
            if self.path and c == self.path[0]:
                fill, fg = theme.START, "white"
            elif self.path and c == self.path[-1]:
                fill, fg = theme.END, "white"
            elif c in self.path:
                fill, fg = theme.ACCENT, "white"
            else:
                fill, fg = theme.NODE, theme.TEXT
            self.create_oval(x - r, y - r, x + r, y + r, fill=fill,
                             outline=theme.NODE_BORDER, width=1.5)
            self.create_text(x, y, text=c, fill=fg, font=("Segoe UI", 9, "bold"))
        if self.path:
            self.create_text(10, 10, anchor="nw", fill=theme.MUTED, font=("Segoe UI", 9),
                             text="Hijau = asal   Merah = tujuan   Biru = transit")
