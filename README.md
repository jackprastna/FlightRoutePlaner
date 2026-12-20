# Flight Route Planner

**Kelompok 12 · Mini Project Praktikum Struktur Data**

Program Python untuk mencari rute penerbangan antarbandara dengan **transit paling sedikit (BFS)** dan menampilkan **alternatif rute (DFS)**. Tersedia dalam dua versi: **CLI** (terminal) dan **GUI** (Tkinter).

> Seluruh data bandara dan rute adalah **simulasi/fiktif**, bukan jadwal penerbangan aktual.

| Anggota | Tanggung jawab |
| --- | --- |
| Zayyan Bagas Fibriyan | Data bandara, Dictionary, Array List, Set, validasi kode |
| Rifhan | Graph adjacency list, Queue, BFS, rute minimum transit |
| Syamil | Stack, DFS alternatif, Single Linked List riwayat, laporan hasil |

---

## Fitur

- Tampilkan, tambah, dan ubah data bandara
- Tambah penerbangan langsung (dua arah)
- Cari rute transit minimum dengan **BFS**
- Cari alternatif rute dengan **DFS** (batas transit dapat diatur)
- Riwayat pencarian, dapat disimpan ke file `.txt`
- Validasi input dan penanganan data kosong atau tidak ditemukan
- GUI dengan peta jaringan bandara, jalur rute disorot warna

## Persyaratan

- Python 3.8 atau lebih baru
- Tanpa library eksternal (hanya Python Standard Library)
- Untuk GUI: Tkinter. Windows dan macOS sudah menyertakannya. Di Linux: `sudo apt install python3-tk`

## Cara Menjalankan

```bash
python main.py        # versi CLI
python main_gui.py    # versi GUI
```

Menjalankan unit test:

```bash
python -m unittest discover -s tests -t .
```

Uji asap GUI di server tanpa layar (Linux): `xvfb-run -a python tests/gui_smoke.py`

---

## Menu CLI

| Menu | Fungsi |
| --- | --- |
| 1 | Tampilkan daftar bandara |
| 2 | Tambah bandara |
| 3 | Ubah data bandara |
| 4 | Tambah penerbangan langsung |
| 5 | Cari rute transit minimum (BFS) |
| 6 | Cari alternatif rute (DFS) |
| 7 | Tampilkan riwayat pencarian |
| 8 | Simpan riwayat ke file |
| 0 | Keluar |

Ketik `b` atau `kembali` pada isian mana pun untuk membatalkan dan kembali ke menu.

## Tab GUI

| Tab | Isi |
| --- | --- |
| Bandara | Tabel bandara, form tambah dan ubah |
| Penerbangan | Tambah penerbangan, daftar penerbangan, peta jaringan |
| Cari Rute | Pilih BFS atau DFS, hasil, daftar alternatif, peta dengan jalur disorot |
| Riwayat | Tabel riwayat pencarian, simpan ke file |

Warna peta: hijau = asal, merah = tujuan, biru = transit.

---

## Contoh Penggunaan (CLI)

Cari rute JKT ke TYO (menu 5):

```
Pilih menu: 5
Bandara asal  : jkt
Bandara tujuan: tyo
Rute minimum transit : JKT-SIN-TYO
Detail               : JKT (Jakarta) -> SIN (Singapura) -> TYO (Tokyo)
Jumlah penerbangan   : 2
Jumlah transit       : 1
```

Alternatif rute (menu 6, batas transit 3):

```
Ditemukan 6 alternatif rute (ditampilkan maks. 5, urut dari transit tersedikit):
  1. JKT-SIN-TYO  (transit: 1)
  2. JKT-KUL-HKG-TYO  (transit: 2)
  3. JKT-SIN-BKK-HKG-TYO  (transit: 3)
  ...
```

Kasus tepi:

| Kasus | Hasil |
| --- | --- |
| Kode tidak terdaftar (`XYZ`) | `Kode bandara XYZ tidak terdaftar.` |
| Format kode salah (`JK1`) | `Kode 'JK1' tidak valid. Gunakan tepat 3 huruf (contoh: JKT).` |
| Asal sama dengan tujuan | `Asal dan tujuan sama (SIN); tidak perlu penerbangan.` |
| Tidak ada jalur (`JKT` ke `PDG`) | `Tidak ada jalur dari JKT ke PDG.` |
| Penerbangan sudah ada | `Penerbangan SIN <-> JKT sudah ada.` |
| Riwayat kosong | `Riwayat pencarian masih kosong.` |

---

## Data Simulasi

11 bandara (kode 3 huruf, simulasi): JKT, SIN, KUL, TYO, BKK, HKG, MNL, SEL, DPS, SYD, PDG.
14 penerbangan langsung dua arah. **PDG sengaja tanpa penerbangan** untuk menguji kasus tidak ada jalur; hubungkan lewat menu "Tambah penerbangan".

## Asumsi

- Penerbangan **dua arah** (graph tak berbobot, undirected).
- Kode bandara: tepat 3 huruf A-Z, tidak peka huruf besar/kecil.
- Jumlah transit = jumlah penerbangan dikurangi 1 (langsung = 0 transit).
- DFS menampilkan rute sederhana (tanpa bandara berulang), batas transit default 3.
- Data hanya disimpan selama program berjalan; riwayat bisa disimpan ke `.txt`.

---

## Struktur Data

| Struktur | Dipakai untuk | Kompleksitas utama |
| --- | --- | --- |
| Dictionary | Registri bandara, adjacency graph, parent BFS | Cari/tambah O(1) |
| Array List | Daftar bandara, jalur rute | Append O(1), tampil O(n) |
| Set | Visited BFS/DFS, edge unik | Cek/tambah O(1) |
| Graph (adjacency list) | Jaringan penerbangan | `add_flight` O(1), ruang O(V+E) |
| Queue (linked node) | Antrean BFS | enqueue/dequeue O(1) |
| Stack (list) | DFS iteratif dan backtracking | push/pop O(1) |
| Single Linked List | Riwayat pencarian | append O(1), tampil O(n) |

BFS berjalan dalam O(V+E). DFS menelusuri semua rute sederhana sehingga kasus terburuknya eksponensial, maka dibatasi oleh batas transit dan jumlah hasil.

## Class dan Fungsi Utama

| Class/fungsi | Lokasi |
| --- | --- |
| `AirportRegistry.add_airport()`, `search_airport()`, `update_airport()` | `services/airport_registry.py` |
| `FlightGraph.add_flight()`, `get_neighbors()` | `structures/graph.py` |
| `RouteService.bfs_route(origin, destination)` | `services/route_service.py` |
| `RouteService.dfs_routes(origin, destination, visited)` | `services/route_service.py` |
| `SearchHistory.append()`, `display()`, `save_to_file()` | `services/search_history.py` |

## Struktur Folder

```
flight_route_planner/
├── main.py                 CLI interaktif
├── main_gui.py             GUI Tkinter
├── gui/
│   ├── app.py              jendela utama
│   ├── theme.py            warna dan font
│   ├── graph_canvas.py     peta jaringan
│   └── tabs/               airports, flights, route, history
├── models/                 airport.py, node.py, search_record.py
├── structures/             graph.py, linked_list.py, queue.py, stack.py
├── services/               airport_registry.py, route_service.py,
│                           search_history.py, report.py, seed_data.py
├── tests/                  test_all.py, gui_smoke.py
└── README.md
```

CLI dan GUI memakai ulang modul `structures/` dan `services/` yang sama.

## Batasan dan Pengembangan

- Graph tak berbobot, harga dan durasi tidak dimodelkan.
- Pengembangan opsional: bobot harga/durasi dengan Dijkstra, penerbangan satu arah, simpan data ke JSON/CSV, fitur hapus.
