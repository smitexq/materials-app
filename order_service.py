import json
from models import Order


class OrderService:

    def create_order(self, material, region):
        price = material.get_price(region)

        return Order(
            product=material.name,
            region=region,
            price=price
        )

    def save_order(self, order, file="order.json"):
        with open(file, "w", encoding="utf-8") as f:
            json.dump(order.__dict__, f, ensure_ascii=False, indent=4)

    def retention_offer(self, catalog, material, region):

        cheapest = catalog.get_cheapest(material.category, region)

        if cheapest.name != material.name:
            return {
                "type": "alternative",
                "material": cheapest,
                "price": cheapest.get_price(region)
            }

        discount_price = round(material.get_price(region) * 0.95, 2)

        return {
            "type": "discount",
            "price": discount_price
        }