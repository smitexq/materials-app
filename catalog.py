import json
from models import Material


class Catalog:

    def __init__(self, file_path: str):
        self.materials = self.load_materials(file_path)

    def load_materials(self, file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        return [Material(**item) for item in data]

    def get_all(self):
        return self.materials

    def get_by_category(self, category):
        return [m for m in self.materials if m.category == category]

    def get_cheapest(self, category, region):
        materials = self.get_by_category(category)
        return min(materials, key=lambda m: m.get_price(region))