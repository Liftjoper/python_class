from dataclasses import dataclass, field
from typing import Tuple


BASE_PRICES = {
    "espresso": 200.0,
    "americano": 250.0,
    "latte": 300.0,
    "cappuccino": 320.0
}

SIZE_MULTIPLIERS = {
    "small": 1.0,
    "medium": 1.2,
    "large": 1.4
}

MILK_PRICES = {
    "none": 0.0,
    "whole": 30.0,
    "skim": 30.0,
    "oat": 60.0,
    "soy": 50.0
}

SYRUP_PRICE = 40.0
ICE_PRICE = 0.2
MAX_SUGAR = 5
MAX_SYRUPS = 4


def validate_base(value: str) -> str:
    if not value or value not in BASE_PRICES:
        raise ValueError(f"Недопустимая база: {value}")
    return value


def validate_size(value: str) -> str:
    if not value or value not in SIZE_MULTIPLIERS:
        raise ValueError(f"Недопустимый размер: {value}")
    return value


def validate_milk(value: str) -> str:
    if value not in MILK_PRICES:
        raise ValueError(f"Недопустимое молоко: {value}")
    return value


def validate_syrups(values: Tuple[str, ...]) -> Tuple[str, ...]:
    if not isinstance(values, tuple):
        raise TypeError("Сиропы должны быть кортежем")
    if len(values) > MAX_SYRUPS:
        raise ValueError(f"Максимум {MAX_SYRUPS} сиропов")
    return values


def validate_sugar(value: int) -> int:
    if not isinstance(value, int) or not (0 <= value <= MAX_SUGAR):
        raise ValueError(f"Сахар должен быть от 0 до {MAX_SUGAR}")
    return value


@dataclass
class CoffeeOrder:
    base: str
    size: str
    milk: str = "none"
    syrups: Tuple[str, ...] = field(default_factory=tuple)
    sugar: int = 0
    iced: bool = False
    _price: float = field(init=False, default=0.0)
    
    def __post_init__(self):
        self.base = validate_base(self.base)
        self.size = validate_size(self.size)
        self.milk = validate_milk(self.milk)
        self.syrups = validate_syrups(self.syrups)
        self.sugar = validate_sugar(self.sugar)
        self._price = self._compute_price()
    
    def _compute_price(self) -> float:
        base_price = BASE_PRICES[self.base]
        size_coef = SIZE_MULTIPLIERS[self.size]
        milk_price = MILK_PRICES[self.milk]
        syrups_cost = len(self.syrups) * SYRUP_PRICE
        ice_cost = ICE_PRICE if self.iced else 0.0
        return (base_price * size_coef) + milk_price + syrups_cost + ice_cost
    
    @property
    def price(self) -> float:
        return self._price
    
    @property
    def description(self) -> str:
        desc_parts = [f"{self.size} {self.base} /"]
        
        if self.milk != "none":
            desc_parts.append(f"with {self.milk} milk")
        
        if self.syrups:
            desc_parts.extend([f"+{syrup}" for syrup in self.syrups])
        
        if self.iced:
            desc_parts.append("(iced)")
        
        if self.sugar > 0:
            desc_parts.append(f"{self.sugar} tsp sugar")
        
        full_desc = " ".join(desc_parts)
        return full_desc if full_desc else f"Цена заказа: {self._price:.2f}"
    
    def __str__(self) -> str:
        return self.description


if __name__ == "__main__":
    order = CoffeeOrder(
        base="cappuccino",
        size="medium",
        milk="whole",
        syrups=("hazelnut",),
        sugar=1,
        iced=False
    )
    
    assert isinstance(order.base, str)
    assert isinstance(order.size, str)
    assert isinstance(order.milk, str)
    assert isinstance(order.syrups, tuple)
    assert isinstance(order.sugar, int)
    assert isinstance(order.iced, bool)
    assert isinstance(order.price, float)
    assert order.price > 0
    
    print(f"Описание: {order.description}")
    print(f"Цена: {order.price:.2f}")
