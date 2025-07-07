import helpers as h
from data import bun_data

class TestBun:

    def test_get_name_check_return_type_str(self, bun):
        name = bun.get_name()
        assert h.is_str(name), f'Имя булки должно быть str: {type(name)}'

    def test_get_price_check_return_type_float(self, bun):
        price = bun.get_price()
        assert h.is_float(price), f'Цена булки должно быть float: {type(price)}'

    def test_get_name_success(self, bun):
        assert bun.get_name() == bun_data[0], 'Имя булки не соответствует заданному'
    
    def test_get_price_success(self, bun):
        assert bun.get_price() == bun_data[1], 'Цена булки не соответствует заданному'
