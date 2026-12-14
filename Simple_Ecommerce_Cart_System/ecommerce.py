from pathlib import Path


ORDER_FILE = Path(__file__).with_name("orders.txt")


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        for item in self.items:
            if item["product"].name.lower() == product.name.lower():
                item["quantity"] += 1
                print(product.name, "quantity increased!")
                return

        self.items.append({
            "product": product,
            "quantity": 1
        })
        print(product.name, "added successfully!")

    def remove_product(self, name):
        for item in self.items:
            if item["product"].name.lower() == name.lower():
                self.items.remove(item)
                print(name, "removed successfully!")
                return

        print("Product not found in cart!")

    def update_quantity(self, name, new_quantity):
        for item in self.items:
            if item["product"].name.lower() == name.lower():
                if new_quantity <= 0:
                    print("Quantity must be greater than zero!")
                    return

                item["quantity"] = new_quantity
                print("Quantity updated successfully!")
                return

        print("Product not found in cart!")

    def display_cart(self):
        if not self.items:
            print("Your cart is empty!")
            return

        print("\n===== SHOPPING CART =====")

        for item in self.items:
            product = item["product"]
            quantity = item["quantity"]
            subtotal = product.price * quantity

            print(
                f"{product.name} | Price: {product.price} | "
                f"Quantity: {quantity} | Subtotal: {subtotal}"
            )

        print("\nGrand Total: Rs.", self.calculate_total())

    def calculate_total(self):
        total = 0

        for item in self.items:
            total += item["product"].price * item["quantity"]

        return total

    def checkout(self):
        if not self.items:
            print("Your cart is empty!")
            return

        bill = "\n===== SHOPPING CART =====\n"

        for item in self.items:
            product = item["product"]
            quantity = item["quantity"]
            subtotal = product.price * quantity

            bill += (
                f"{product.name} | Price: {product.price} | "
                f"Quantity: {quantity} | Subtotal: {subtotal}\n"
            )

        bill += f"\nGrand Total: Rs. {self.calculate_total()}\n"
        bill += "Thank you for shopping!\n"

        print(bill)

        with open(ORDER_FILE, "a", encoding="utf-8") as file:
            file.write(bill)
            file.write("\n")

        print("Order saved successfully in orders.txt!")

        self.items.clear()


products = [
    Product("Laptop", 50000),
    Product("Mobile", 20000),
    Product("Headphones", 2000)
]

cart = ShoppingCart()

while True:
    print("\n===== E-COMMERCE MENU =====")
    print("1. View Products")
    print("2. Add Product")
    print("3. Remove Product")
    print("4. Update Quantity")
    print("5. View Cart")
    print("6. Checkout")
    print("7. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            print("\n===== AVAILABLE PRODUCTS =====")

            for product in products:
                print(f"{product.name} - Rs. {product.price}")

        elif choice == 2:
            name = input("Enter product name: ")

            found = False

            for product in products:
                if product.name.lower() == name.lower():
                    cart.add_product(product)
                    found = True
                    break

            if not found:
                print("Product not available!")

        elif choice == 3:
            name = input("Enter product name to remove: ")
            cart.remove_product(name)

        elif choice == 4:
            name = input("Enter product name: ")

            try:
                quantity = int(input("Enter new quantity: "))
                cart.update_quantity(name, quantity)
            except ValueError:
                print("Please enter a valid quantity!")

        elif choice == 5:
            cart.display_cart()

        elif choice == 6:
            cart.checkout()

        elif choice == 7:
            print("Thank you! Visit again.")
            break

        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Please enter a valid number!")
        