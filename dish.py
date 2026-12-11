class Dish:
    def __init__(self, dish_id, name, category, price):
        self.dish_id = dish_id
        self.name = name
        self.category = category
        self.price = price

    def display(self):
        return (
            f"ID: {self.dish_id}, "
            f"Name: {self.name}, "
            f"Category: {self.category}, "
            f"Price: {self.price} KZT"
        )
