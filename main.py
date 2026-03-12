from catalog import Catalog
from order_service import OrderService
from models import Order
import os

REGIONS = ["СПБ", "МСК"]


def choose_region():
    print("\nВыберите регион")

    for i, r in enumerate(REGIONS, 1):
        print(i, r)

    while True:
        try:
            choice = int(input("> "))
            return REGIONS[choice - 1]
        except:
            print("Ошибка ввода")


def choose_material(materials, region):

    print("\nКаталог товаров:")

    for i, m in enumerate(materials, 1):
        print(i, m.name, "-", m.get_price(region), "руб")

    while True:
        try:
            choice = int(input("\nВыберите товар: "))
            return materials[choice - 1]
        except:
            print("Ошибка ввода")


def main():

    base_dir = os.path.dirname(__file__)
    file_path = os.path.join(base_dir, "materials.json")

    catalog = Catalog(file_path)
    order_service = OrderService()

    while True:

        region = choose_region()

        materials = catalog.get_all()

        material = choose_material(materials, region)

        price = material.get_price(region)

        print("\nВаш заказ:")
        print(material.name, "-", price, "руб")

        confirm = input("Оформляем заявку? y/n ")

        if confirm.lower() == "y":

            order = order_service.create_order(material, region)
            order_service.save_order(order)

            print("Заявка сохранена")

        else:

            offer = order_service.retention_offer(catalog, material, region)

            if offer["type"] == "alternative":

                print("\nПредлагаем более дешевый аналог:")
                print(offer["material"].name, "-", offer["price"], "руб")

                confirm2 = input("Оформляем заявку на этот товар? y/n ")

                if confirm2.lower() == "y":

                    order = order_service.create_order(
                        offer["material"], region
                    )

                    order_service.save_order(order)

                    print("Заявка сохранена")

                else:
                    print("Заказ отменён")

            else:

                print("\nМы можем предложить скидку 5%")
                print("Новая цена:", offer["price"], "руб")

                confirm2 = input("Оформляем заявку со скидкой? y/n ")

                if confirm2.lower() == "y":

                    order = Order(
                        product=material.name,
                        region=region,
                        price=offer["price"]
                    )

                    order_service.save_order(order)

                    print("Заявка сохранена")

                else:
                    print("Заказ отменён")

        print("\n---------------------------")
        print("Новый заказ...\n")


if __name__ == "__main__":
    main()