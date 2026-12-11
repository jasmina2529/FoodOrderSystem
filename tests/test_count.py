import unittest
from unittest.mock import patch

import main
from dish import Dish


class TestCountDishes(unittest.TestCase):

    def test_count_dishes(self):
        main.dishes.clear()
        main.dishes.append(Dish("1", "Plov", "Main course", 2500))
        main.dishes.append(Dish("2", "Lagman", "Main course", 2200))

        with patch("builtins.print") as mock_print:
            main.count_dishes()

        mock_print.assert_called_with("Total dishes in menu: 2")


if __name__ == "__main__":
    unittest.main()
