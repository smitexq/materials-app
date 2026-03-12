from dataclasses import dataclass


@dataclass
class Material:
    name: str
    category: str
    prices: dict

    def get_price(self, region: str) -> float:
        return self.prices.get(region)


@dataclass
class Order:
    product: str
    region: str
    price: float