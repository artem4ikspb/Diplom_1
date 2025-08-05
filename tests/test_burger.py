import pytest
from unittest.mock import Mock, patch
from data import bun_data, ingridient_data, ingridient_data2
from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient


class TestBurger:
    
    @pytest.mark.parametrize(
            'bun', [bun_data]
    )
    def test_set_buns_success(self, burger_new, bun):
        burger_new.set_buns(Bun(*bun))
        assert burger_new.bun.name == bun_data[0] and len(burger_new.ingredients) == 0

    @pytest.mark.parametrize(
            'ingredient', [ingridient_data2]
    )
    def test_add_ingredient_success(self, burger_new, ingredient):
        burger_new.add_ingredient(Ingredient(*ingredient))
        assert burger_new.ingredients[0].name == ingredient[1] and burger_new.bun is None

    @pytest.mark.parametrize(
            'ingredient', [ingridient_data2]
    )
    def test_move_ingredient_in_burger(self, burger_half_ready, ingredient):
        ing = Ingredient(*ingredient)
        burger_half_ready.add_ingredient(ing)
        burger_half_ready.move_ingredient(0,1)
        assert burger_half_ready.ingredients[0].name == ingredient[1]
    
    def test_remove_ingredient_from_burger(self, burger_half_ready):
        burger_half_ready.remove_ingredient(0)
        assert len(burger_half_ready.ingredients) == 0
    
    @pytest.mark.parametrize(
            "bun_price, ing_price, result",
            [[20,20,60],[0,20,20],[100,0,200]]
            )
    def test_get_price_burger_success(self, bun_price, ing_price, result):
        bun_mock = Mock()
        ingredient_mock = Mock()
        ingredient_mock.get_price.return_value = ing_price
        bun_mock.get_price.return_value = bun_price
        burger = Burger()
        burger.set_buns(bun_mock)
        burger.add_ingredient(ingredient_mock)
        assert burger.get_price() == result
    
    @patch('praktikum.bun.Bun.get_name')
    @patch('praktikum.ingredient.Ingredient.get_name')
    @patch('praktikum.ingredient.Ingredient.get_type')
    def test_get_receipt_burger(self, mock_ing_type, mock_ing_name, mock_bun_name, burger_half_ready):
        mock_bun_name.return_value = bun_data[0]
        mock_ing_type.return_value = ingridient_data[0]
        mock_ing_name.return_value = ingridient_data[1]
        receipt_price = burger_half_ready.get_price()
        receipt = burger_half_ready.get_receipt()
        assert bun_data[0], ingridient_data[0] in receipt 
        assert ingridient_data[1] in receipt 
        assert str(receipt_price) in receipt

