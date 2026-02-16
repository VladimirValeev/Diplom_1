import pytest

from tests.helpers import make_ingredient
from tests import data


class TestBurger:
    def test_set_buns_sets_bun(self, burger, bun):
        burger.set_buns(bun)
        assert burger.bun == bun

    def test_add_ingredient_appends_to_list(self, burger):
        ingr = make_ingredient(
            name=data.DEFAULT_INGREDIENT_NAME,
            price=data.DEFAULT_INGREDIENT_PRICE,
            ingredient_type=data.DEFAULT_INGREDIENT_TYPE,
        )
        burger.add_ingredient(ingr)
        assert burger.ingredients == [ingr]

    def test_remove_ingredient_deletes_by_index(self, burger):
        ingr1 = make_ingredient(name=data.REMOVE_NAMES[0])
        ingr2 = make_ingredient(name=data.REMOVE_NAMES[1])
        ingr3 = make_ingredient(name=data.REMOVE_NAMES[2])
        burger.ingredients = [ingr1, ingr2, ingr3]

        burger.remove_ingredient(1)

        assert burger.ingredients == [ingr1, ingr3]

    @pytest.mark.parametrize("items, index, new_index, expected_order", data.MOVE_CASES)
    def test_move_ingredient_reorders_list(self, burger, items, index, new_index, expected_order):
        ingrs = [make_ingredient(name=x) for x in items]
        burger.ingredients = ingrs

        burger.move_ingredient(index, new_index)

        assert [i.get_name() for i in burger.ingredients] == expected_order

    @pytest.mark.parametrize("ingredient_prices, expected_total", data.PRICE_CASES)
    def test_get_price_calculates_correct_total(self, burger, bun, ingredient_prices, expected_total):
        burger.set_buns(bun)
        burger.ingredients = [make_ingredient(price=p) for p in ingredient_prices]

        assert burger.get_price() == expected_total

    def test_get_receipt_formats_receipt_correctly(self, burger, bun):
        burger.set_buns(bun)

        ingr1 = make_ingredient(
            name=data.RECEIPT_SAUCE_NAME,
            price=data.RECEIPT_SAUCE_PRICE,
            ingredient_type=data.RECEIPT_SAUCE_TYPE,
        )
        ingr2 = make_ingredient(
            name=data.RECEIPT_FILLING_NAME,
            price=data.RECEIPT_FILLING_PRICE,
            ingredient_type=data.RECEIPT_FILLING_TYPE,
        )
        burger.ingredients = [ingr1, ingr2]

        receipt = burger.get_receipt()

        # Важно: Burger.get_receipt() добавляет "(==== ... ====)\n" как элемент списка,
        # а потом делает "\n".join(...), поэтому между нижней булкой и Price будет пустая строка.
        expected = (
            f"(==== {data.BUN_NAME} ====)\n"
            f"= sauce {data.RECEIPT_SAUCE_NAME} =\n"
            f"= filling {data.RECEIPT_FILLING_NAME} =\n"
            f"(==== {data.BUN_NAME} ====)\n\n"
            f"Price: 130.0"
        )

        assert receipt == expected
