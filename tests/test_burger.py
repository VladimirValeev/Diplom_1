import pytest
from unittest.mock import Mock

from burger import Burger


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def bun():
    b = Mock()
    b.get_name.return_value = "Space bun"
    b.get_price.return_value = 50
    return b


def make_ingredient(name="Sauce", price=10, type_value="SAUCE"):
    ingr = Mock()
    ingr.get_name.return_value = name
    ingr.get_price.return_value = price

    # В коде Burger используется: str(ingredient.get_type()).lower()
    # Поэтому важно, чтобы str(type) возвращал строку, например "SAUCE"
    t = Mock()
    t.__str__ = Mock(return_value=type_value)
    ingr.get_type.return_value = t

    return ingr


def test_set_buns_sets_bun(burger, bun):
    burger.set_buns(bun)
    assert burger.bun == bun


def test_add_ingredient_appends_to_list(burger):
    ingr = make_ingredient()
    burger.add_ingredient(ingr)
    assert burger.ingredients == [ingr]


def test_remove_ingredient_deletes_by_index(burger):
    ingr1 = make_ingredient(name="I1")
    ingr2 = make_ingredient(name="I2")
    ingr3 = make_ingredient(name="I3")
    burger.ingredients = [ingr1, ingr2, ingr3]

    burger.remove_ingredient(1)

    assert burger.ingredients == [ingr1, ingr3]


@pytest.mark.parametrize(
    "items, index, new_index, expected_order",
    [
        (["A", "B", "C"], 0, 2, ["B", "C", "A"]),
        (["A", "B", "C"], 2, 0, ["C", "A", "B"]),
        (["A", "B", "C", "D"], 1, 1, ["A", "B", "C", "D"]),
    ],
)
def test_move_ingredient_reorders_list(burger, items, index, new_index, expected_order):
    ingrs = [make_ingredient(name=x) for x in items]
    burger.ingredients = ingrs

    burger.move_ingredient(index, new_index)

    assert [i.get_name() for i in burger.ingredients] == expected_order


@pytest.mark.parametrize(
    "ingredient_prices, expected_total",
    [
        ([], 100),            # bun 50*2
        ([10], 110),
        ([10, 20, 5], 135),
    ],
)
def test_get_price_calculates_correct_total(burger, bun, ingredient_prices, expected_total):
    burger.set_buns(bun)
    burger.ingredients = [make_ingredient(price=p) for p in ingredient_prices]

    assert burger.get_price() == expected_total


def test_get_receipt_formats_receipt_correctly(burger, bun):
    burger.set_buns(bun)
    ingr1 = make_ingredient(name="Spicy-X", price=10, type_value="SAUCE")
    ingr2 = make_ingredient(name="Meteor meat", price=20, type_value="FILLING")
    burger.ingredients = [ingr1, ingr2]

    receipt = burger.get_receipt()

    assert "(==== Space bun ====)" in receipt
    assert "= sauce Spicy-X =" in receipt
    assert "= filling Meteor meat =" in receipt

    # self.get_price() возвращает float, поэтому допускаем "130" или "130.0"
    assert "Price: 130" in receipt
