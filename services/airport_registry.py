"""Registri bandara: Dictionary (kode -> Airport) + Array List + Set."""
from models.airport import Airport


class AirportRegistry:
    def __init__(self):
        self._airports = {}     # Dictionary: kode IATA simulasi -> Airport
        self._order = []        # Array List: urutan penambahan

    @staticmethod
    def normalize_code(code):
        return str(code).strip().upper()

    @classmethod
    def validate_format(cls, code):
        """Kode simulasi: tepat 3 huruf A-Z. Mengembalikan kode ter-normalisasi."""
        code = cls.normalize_code(code)
        if not (len(code) == 3 and code.isascii() and code.isalpha()):
            raise ValueError(
                f"Kode '{code}' tidak valid. Gunakan tepat 3 huruf (contoh: JKT).")
        return code

    def add_airport(self, code, name, city):          # O(1)
        code = self.validate_format(code)
        name, city = str(name).strip(), str(city).strip()
        if not name or not city:
            raise ValueError("Nama bandara dan kota tidak boleh kosong.")
        if code in self._airports:
            raise ValueError(f"Kode {code} sudah terdaftar.")
        airport = Airport(code, name, city)
        self._airports[code] = airport
        self._order.append(code)
        return airport

    def update_airport(self, code, name=None, city=None):   # O(1)
        airport = self.require_airport(code)
        if name is not None and name.strip():
            airport.name = name.strip()
        if city is not None and city.strip():
            airport.city = city.strip()
        return airport

    def search_airport(self, code):                   # O(1) rata-rata
        """Kembalikan Airport atau None bila tidak ditemukan / format salah."""
        return self._airports.get(self.normalize_code(code))

    def require_airport(self, code):
        """Validasi format + keberadaan; raise ValueError dengan pesan jelas."""
        code = self.validate_format(code)
        airport = self._airports.get(code)
        if airport is None:
            raise ValueError(f"Kode bandara {code} tidak terdaftar.")
        return airport

    def list_airports(self):                          # O(n)
        return [self._airports[c] for c in self._order]

    def unique_cities(self):                          # Set: kota unik
        return {a.city for a in self._airports.values()}

    def is_empty(self):
        return not self._order

    def __len__(self):
        return len(self._order)
