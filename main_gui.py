"""KELOMPOK 12 - Flight Route Planner (versi GUI Tkinter, data simulasi).
Jalankan: python main_gui.py   (versi CLI tetap: python main.py)"""
import sys

try:
    import tkinter  # noqa: F401
except ImportError:
    sys.exit("Tkinter tidak tersedia. Linux: sudo apt install python3-tk "
             "(Windows/macOS: pasang Python dari python.org). Atau pakai: python main.py")

from gui.app import FlightPlannerApp


def main():
    FlightPlannerApp().mainloop()


if __name__ == "__main__":
    main()
