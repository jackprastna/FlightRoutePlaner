"""Model data bandara (kode IATA simulasi)."""
from dataclasses import dataclass


@dataclass
class Airport:
    code: str
    name: str
    city: str

    def __str__(self):
        return f"{self.code} - {self.name} ({self.city})"
