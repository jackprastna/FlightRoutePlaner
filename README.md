# Flight Route Planner - Kelompok 12 (Praktikum Struktur Data)
Simulasi pencarian rute penerbangan berbasis Python CLI (Python 3.8+, tanpa library eksternal).
Data bandara dan rute adalah SIMULASI, bukan jadwal penerbangan aktual.

Jalankan: `python main.py`   |   Uji: `python -m unittest discover -s tests -t .`

Menu: 1 Tampil bandara | 2 Tambah bandara | 3 Ubah bandara | 4 Tambah penerbangan |
5 Rute minimum transit (BFS) | 6 Alternatif rute (DFS) | 7 Riwayat | 8 Simpan riwayat | 0 Keluar.
Ketik `b` pada isian mana pun untuk kembali ke menu.

## Versi GUI (Tkinter)
Jalankan: `python main_gui.py` (Linux: `sudo apt install python3-tk` bila belum ada).
Tab: Bandara | Penerbangan | Cari Rute (BFS/DFS + peta jaringan) | Riwayat (+ simpan ke file).
GUI memakai ulang `structures/` dan `services/` yang sama dengan CLI.
Uji asap GUI: `xvfb-run -a python tests/gui_smoke.py` (server tanpa layar).
