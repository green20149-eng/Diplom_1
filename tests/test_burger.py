from unittest.mock import Mock
import pytest
from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


def test_set_buns_sets_bun():
    burger = Burger()
    bun = Mock(spec=Bun)
    burger.set_buns(bun)
    assert burger.bun is bun


def test_add_ingredient_adds_ingredient():
    burger = Burger()
    ingredient = Mock(spec=Ingredient)
    burger.add_ingredient(ingredient)
    assert burger.ingredients == [ingredient]


def test_remove_ingredient_removes_ingredient_by_index():
    burger = Burger()
    first = Mock(spec=Ingredient)
    second = Mock(spec=Ingredient)
    burger.ingredients = [first, second]
    burger.remove_ingredient(0)
    assert burger.ingredients == [second]


@pytest.mark.parametrize(
    'index, new_index, expected_order',
    [
        (0, 2, [1, 2, 0]),
        (2, 0, [2, 0, 1]),
        (1, 0, [1, 0, 2]),
    ]
)
def test_move_ingredient_changes_order(index, new_index, expected_order):
    burger = Burger()
    ingredients = [Mock(spec=Ingredient) for _ in range(3)]
    burger.ingredients = ingredients.copy()

    burger.move_ingredient(index, new_index)

    assert burger.ingredients == [ingredients[i] for i in expected_order]


def test_get_price_returns_buns_and_ingredients_total():
    burger = Burger()
    bun = Mock(spec=Bun)
    bun.get_price.return_value = 100
    first = Mock(spec=Ingredient)
    first.get_price.return_value = 50
    second = Mock(spec=Ingredient)
    second.get_price.return_value = 75
    burger.set_buns(bun)
    burger.ingredients = [first, second]

    result = burger.get_price()

    assert result == 325
    bun.get_price.assert_called_once_with()
    first.get_price.assert_called_once_with()
    second.get_price.assert_called_once_with()


def test_get_receipt_returns_formatted_receipt():
    burger = Burger()
    bun = Mock(spec=Bun)
    bun.get_name.return_value = 'test bun'
    bun.get_price.return_value = 100

    sauce = Mock(spec=Ingredient)
    sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
    sauce.get_name.return_value = 'hot sauce'
    sauce.get_price.return_value = 50

    filling = Mock(spec=Ingredient)
    filling.get_type.return_value = INGREDIENT_TYPE_FILLING
    filling.get_name.return_value = 'cutlet'
    filling.get_price.return_value = 75

    burger.set_buns(bun)
    burger.ingredients = [sauce, filling]

    expected_receipt = (
        '(==== test bun ====)\n'
        '= sauce hot sauce =\n'
        '= filling cutlet =\n'
        '(==== test bun ====)\n\n'
        'Price: 325'
    )

    assert burger.get_receipt() == expected_receipt
