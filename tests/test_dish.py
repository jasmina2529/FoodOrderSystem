import unittest
from dish import Dish


class TestDish(unittest.TestCase):

    def test_dish_creation(self):
        dish = Dish(
            "1", "Plov", "Main course", 2500
        )

        self.assertEqual(dish.dish_id, "1")
        self.assertEqual(dish.name, "Plov")
        self.assertEqual(dish.category, "Main course")
        self.assertEqual(dish.price, 2500)

    def test_dish_display(self):
        dish = Dish(
            "2", "Lagman", "Main course", 2200
        )

        result = dish.display()

        self.assertIn("Lagman", result)
        self.assertIn("2200", result)


if __name__ == "__main__":
    unittest.main()
