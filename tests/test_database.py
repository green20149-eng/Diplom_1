from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


def test_available_buns_returns_all_buns():
    database = Database()
    buns = database.available_buns()

    actual = [(bun.get_name(), bun.get_price()) for bun in buns]
    expected = [
        ('black bun', 100),
        ('white bun', 200),
        ('red bun', 300),
    ]

    assert actual == expected


def test_available_ingredients_returns_all_ingredients():
    database = Database()
    ingredients = database.available_ingredients()

    actual = [
        (ingredient.get_type(), ingredient.get_name(), ingredient.get_price())
        for ingredient in ingredients
    ]
    expected = [
        (INGREDIENT_TYPE_SAUCE, 'hot sauce', 100),
        (INGREDIENT_TYPE_SAUCE, 'sour cream', 200),
        (INGREDIENT_TYPE_SAUCE, 'chili sauce', 300),
        (INGREDIENT_TYPE_FILLING, 'cutlet', 100),
        (INGREDIENT_TYPE_FILLING, 'dinosaur', 200),
        (INGREDIENT_TYPE_FILLING, 'sausage', 300),
    ]

    assert actual == expected
