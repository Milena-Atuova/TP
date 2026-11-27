from abc import ABC, abstractmethod


class ClothingStock(ABC):
    @abstractmethod
    def get_stock(self, size):
        pass


class OldClothingSystem:
    def __init__(self):
        self.stock = {
            44: 5,
            46: 8,
            48: 3,
            50: 0
        }

    def check_quantity(self, numeric_size):
        return self.stock.get(numeric_size, 0)


class SizeAdapter(ClothingStock):
    def __init__(self, old_system):
        self._old_system = old_system
        self._sizes = {
            "S": 44,
            "M": 46,
            "L": 48,
            "XL": 50
        }

    def get_stock(self, size):
        if size not in self._sizes:
            raise ValueError("Неизвестный размер одежды")

        numeric_size = self._sizes[size]
        return self._old_system.check_quantity(numeric_size)
