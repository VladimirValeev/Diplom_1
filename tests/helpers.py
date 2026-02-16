from unittest.mock import Mock
from ingredient_types import INGREDIENT_TYPE_SAUCE


def make_ingredient(name: str = "Sauce", price: float = 10.0, ingredient_type: str = INGREDIENT_TYPE_SAUCE):
    ingr = Mock()
    ingr.get_name.return_value = name
    ingr.get_price.return_value = float(price)

    # В Burger используется: str(ingredient.get_type()).lower()
    # Если вернуть строку "SAUCE"/"FILLING" — всё будет корректно.
    ingr.get_type.return_value = ingredient_type

    return ingr
