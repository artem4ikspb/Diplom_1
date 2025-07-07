import pytest
from data import bun_data, ingridient_data
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


@pytest.fixture
def bun():
    return Bun(*bun_data)


@pytest.fixture
def ingridient():
    return Ingredient(*ingridient_data)