import helpers as h
from data import ingridient_data as data

class TestIngridients:

    def test_get_type_check_return_type_str(self, ingredient):
        ingr = ingredient.get_type()
        assert h.is_str(ingr), 'Возвращаемый type (тип ингридиента) не соответствует ожидаемому'

    def test_get_name_check_return_type_str(self, ingredient):
        name = ingredient.get_name()
        assert h.is_str(name), 'Возвращаемый type (Имя) не соответствует ожидаемому'

    def test_get_price_check_return_type_float(self, ingredient):
        price = ingredient.get_price()
        assert h.is_float(price), 'Возвращаемый type (Цена) не соответствует ожидаемому'

    def test_get_type_success(self, ingredient):
        assert ingredient.get_type() == data[0], 'Тип ингридиента не соответствует заданному'

    def test_get_name_success(self, ingredient):
        assert ingredient.get_name() == data[1], 'Имя ингридиента не соответствует заданному'

    def test_get_price_success(self, ingredient):
        assert ingredient.get_price() == data[2], 'Цена ингридиента не соответствует заданной'