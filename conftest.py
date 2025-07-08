import pytest
from data import bun_data, ingridient_data
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.burger import Burger


@pytest.fixture(scope='function')
def bun():
    return Bun(*bun_data)


@pytest.fixture(scope='function')
def ingredient():
    return Ingredient(*ingridient_data)


@pytest.fixture(scope='function')
def burger_new():
    return Burger()


@pytest.fixture(scope='function')
def burger_half_ready(burger_new):
    burger_new.add_ingredient(Ingredient(*ingridient_data))
    burger_new.set_buns(Bun(*bun_data))
    return burger_new