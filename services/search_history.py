"""Riwayat pencarian rute memakai Single Linked List."""
from structures.linked_list import SingleLinkedList


class SearchHistory:
    def __init__(self):
        self._list = SingleLinkedList()

    def append(self, record):          # O(1)
        self._list.append(record)

    def records(self):                 # O(n)
        return self._list.to_list()

    def lines(self):                   # O(n)
        return [f"{i}. [{r.timestamp}] [{r.method}] {r.origin} -> "
                f"{r.destination} : {r.summary()}"
                for i, r in enumerate(self._list.traverse(), start=1)]

    def display(self):                 # O(n)
        if self._list.is_empty():
            print("Riwayat pencarian masih kosong.")
            return
        print("=== RIWAYAT PENCARIAN ===")
        for line in self.lines():
            print(line)

    def save_to_file(self, path="riwayat_pencarian.txt"):
        """Simpan ke file teks; mengembalikan jumlah baris tersimpan."""
        lines = self.lines()
        if not lines:
            raise ValueError("Riwayat kosong, tidak ada yang disimpan.")
        with open(path, "w", encoding="utf-8") as f:
            f.write("RIWAYAT PENCARIAN RUTE (data simulasi)\n")
            f.write("\n".join(lines) + "\n")
        return len(lines)

    def __len__(self):
        return len(self._list)
