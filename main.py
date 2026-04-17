from typing import Tuple, Optional


class CoffeeOrder:
    # Константы цен и лимитов
    BASE_PRICES = {
        "espresso": 200.0,
        "americano": 250.0,
        "latte": 300.0,
        "cappuccino": 320.0,
    }

    SIZE_MULTIPLIERS = {
        "small": 1.0,
        "medium": 1.2,
        "large": 1.4,
    }

    MILK_PRICES = {
        "none": 0.0,
        "whole": 30.0,
        "skim": 30.0,
        "oat": 60.0,
        "soy": 50.0,
    }

    SYRUP_PRICE = 40.0
    ICE_PRICE = 0.2
    MAX_SUGAR = 5
    MAX_SYRUPS = 4

    def __init__(
        self,
        base: str,
        size: str,
        milk: str = "none",
        syrups: Tuple[str, ...] = (),
        sugar: int = 0,
        iced: bool = False,
    ) -> None:
        # Валидация обязательных полей
        if not base or base not in self.BASE_PRICES:
            raise ValueError(
                f"Недопустимая база: '{base}'. "
                f"Допустимые: {list(self.BASE_PRICES.keys())}"
            )

        if not size or size not in self.SIZE_MULTIPLIERS:
            raise ValueError(
                f"Недопустимый размер: '{size}'. "
                f"Допустимые: {list(self.SIZE_MULTIPLIERS.keys())}"
            )

        if milk not in self.MILK_PRICES:
            raise ValueError(
                f"Недопустимое молоко: '{milk}'. "
                f"Допустимые: {list(self.MILK_PRICES.keys())}"
            )

        if not isinstance(syrups, tuple):
            raise TypeError("Сиропы должны быть кортежем строк")
        if len(syrups) > self.MAX_SYRUPS:
            raise ValueError(
                f"Максимальное количество сиропов: {self.MAX_SYRUPS}"
            )

        if not isinstance(sugar, int):
            raise TypeError("Сахар должен быть целым числом")
        if not (0 <= sugar <= self.MAX_SUGAR):
            raise ValueError(
                f"Сахар должен быть от 0 до {self.MAX_SUGAR}"
            )

        if not isinstance(iced, bool):
            raise TypeError("Лёд должен быть булевым значением")

        self.base = base
        self.size = size
        self.milk = milk
        self.syrups = syrups
        self.sugar = sugar
        self.iced = iced

    @property
    def price(self) -> float:
        """Рассчитывает итоговую цену напитка."""
        # Базовая цена с учётом размера
        base_price = self.BASE_PRICES[self.base] * self.SIZE_MULTIPLIERS[self.size]

        # Добавки
        milk_price = self.MILK_PRICES[self.milk]
        syrups_price = len(self.syrups) * self.SYRUP_PRICE
        ice_price = self.ICE_PRICE if self.iced else 0.0

        total = base_price + milk_price + syrups_price + ice_price
        return round(total, 2)

    @property
    def description(self) -> str:
        """Формирует человекочитаемое описание заказа."""
        parts = [f"{self.size} {self.base}"]

        # Молоко, если не none
        if self.milk != "none":
            parts.append(f"with {self.milk} milk")

        # Сиропы, если есть
        if self.syrups:
            syrups_str = ", ".join(self.syrups)
            parts.append(f"+{syrups_str} syrup" + ("s" if len(self.syrups) > 1 else ""))

        # Лёд
        if self.iced:
            parts.append("(iced)")

        # Сахар
        if self.sugar > 0:
            tsp = "tsp" if self.sugar == 1 else "tsps"
            parts.append(f"{self.sugar} {tsp} sugar")

        return " ".join(parts)

    def __str__(self) -> str:
        return self.description


if __name__ == "__main__":
    # Проверка работы класса
    try:
        # Базовый заказ
        order1 = CoffeeOrder(
            base="latte",
            size="medium",
            milk="oat",
            syrups=("vanilla", "caramel"),
            sugar=2,
            iced=True,
        )
        print("Заказ 1:", order1)
        print(f"Цена: {order1.price} руб.\n")

        # Минимальный заказ
        order2 = CoffeeOrder(base="espresso", size="small")
        print("Заказ 2:", order2)
        print(f"Цена: {order2.price} руб.\n")

        # Проверка лимитов (ожидается исключение)
        # order3 = CoffeeOrder(base="latte", size="large", syrups=("a","b","c","d","e"))
        # print(order3)
        # print(order3.price)

        # Проверка недопустимой базы
        # order4 = CoffeeOrder(base="mocha", size="small")
        # print(order4)

    except Exception as e:
        print(f"Ошибка: {e}")