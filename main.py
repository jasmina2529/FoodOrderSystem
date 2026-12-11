from dish import Dish


dishes = []
orders = []


def add_dish():
    dish_id = input("Dish ID: ")
    name = input("Dish name: ")
    category = input("Category: ")
    price = float(input("Price (KZT): "))

    if any(d.dish_id == dish_id for d in dishes):
        print("This ID already exists!")
        return

    if price <= 0:
        print("Price must be greater than 0!")
        return

    dish = Dish(dish_id, name, category, price)
    dishes.append(dish)

    print("Dish added successfully!")


def show_menu():
    if not dishes:
        print("Menu is empty!")
        return

    for dish in dishes:
        print(dish.display())


def search_dish():
    keyword = input("Enter Dish ID or name: ").strip().lower()

    found = False

    for dish in dishes:
        if dish.dish_id == keyword or keyword in dish.name.lower():
            print(dish.display())
            found = True

    if not found:
        print("Dish not found!")


def place_order():
    dish_id = input("Enter Dish ID to order: ")
    quantity = int(input("Quantity: "))

    if quantity <= 0:
        print("Quantity must be greater than 0!")
        return

    for dish in dishes:
        if dish.dish_id == dish_id:
            orders.append((dish, quantity))
            print(f"Ordered: {quantity} x {dish.name}")
            return

    print("Dish not found!")


def calculate_order_total():
    if not orders:
        print("No orders yet!")
        return

    total = sum(dish.price * quantity for dish, quantity in orders)

    print(f"Order total: {total:.2f} KZT")


def count_dishes():
    print(f"Total dishes in menu: {len(dishes)}")


def menu():
    while True:
        print("\n===== ONLINE FOOD ORDERING SYSTEM =====")
        print("1. Add dish")
        print("2. Show menu")
        print("3. Search dish")
        print("4. Place order")
        print("5. Calculate order total")
        print("6. Count dishes")
        print("0. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_dish()
        elif choice == "2":
            show_menu()
        elif choice == "3":
            search_dish()
        elif choice == "4":
            place_order()
        elif choice == "5":
            calculate_order_total()
        elif choice == "6":
            count_dishes()
        elif choice == "0":
            print("Program finished.")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    menu()
