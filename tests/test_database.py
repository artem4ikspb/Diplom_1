from praktikum.database import Database

class TestDatabase:

    def test_available_buns(self):
        db = Database()
        assert len(db.available_buns()) == 3

    def test_available_ingredients(self):
        db = Database()
        assert len(db.available_ingredients()) == 6
