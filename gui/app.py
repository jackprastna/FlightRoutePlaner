"""Jendela utama GUI. Memakai ulang modul structures/ dan services/ yang sama dengan CLI."""
import tkinter as tk
from tkinter import ttk, messagebox
from gui import theme
from gui.tabs.airports_tab import AirportsTab
from gui.tabs.flights_tab import FlightsTab
from gui.tabs.route_tab import RouteTab
from gui.tabs.history_tab import HistoryTab
from structures.graph import FlightGraph
from services.airport_registry import AirportRegistry
from services.route_service import RouteService
from services.search_history import SearchHistory
from services.seed_data import load_sample_data
from services.report import DISCLAIMER


class FlightPlannerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flight Route Planner - Kelompok 12 (data simulasi)")
        self.geometry("1040x700")
        self.minsize(920, 620)
        self.configure(bg=theme.BG)

        self.registry = AirportRegistry()
        self.graph = FlightGraph()
        self.history = SearchHistory()
        load_sample_data(self.registry, self.graph)
        self.service = RouteService(self.graph)

        style = ttk.Style(self)
        style.configure(".", font=theme.FONT)
        style.configure("Treeview", rowheight=24)

        ttk.Label(self, text="Flight Route Planner", font=theme.FONT_TITLE).pack(
            anchor="w", padx=16, pady=(12, 0))
        ttk.Label(self, text=DISCLAIMER, foreground=theme.MUTED).pack(anchor="w", padx=16)

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=12, pady=10)
        self.airports_tab = AirportsTab(self.notebook, self)
        self.flights_tab = FlightsTab(self.notebook, self)
        self.route_tab = RouteTab(self.notebook, self)
        self.history_tab = HistoryTab(self.notebook, self)
        self.tabs = [self.airports_tab, self.flights_tab, self.route_tab, self.history_tab]
        for t in self.tabs:
            self.notebook.add(t, text=t.title)

        self.status_var = tk.StringVar(value="Siap.")
        ttk.Label(self, textvariable=self.status_var, foreground=theme.MUTED).pack(
            anchor="w", padx=16, pady=(0, 8))
        self.notebook.bind("<<NotebookTabChanged>>", lambda e: self.refresh_all())
        self.refresh_all()

    def refresh_all(self):
        for t in self.tabs:
            t.refresh()

    def status(self, text):
        self.status_var.set(text)

    def error(self, message):
        self.status(message)
        messagebox.showerror("Input tidak valid", message, parent=self)
