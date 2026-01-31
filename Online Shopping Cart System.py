# Online Shopping Cart System using Python OOP

class Product:
    store_name = "Smart Mart"   # class variable

    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price

    def display(self):
        print(f"ID: {self.pid}, Name: {self.name}, Price: ₹{self.price}")


class Cart:
    def __init__(self):
        self.products = []   # aggregation

    def add_product(self, product):
        self.products.append(product)
        print("Product added to cart")

    def remove_product(self, pid):
        for p in self.products:
            if p.pid == pid:
                self.products.remove(p)
                print("Product removed from cart")
                return
        print("Product not found")

    def show_cart(self):
        if not self.products:
            print("Cart is empty")
            return
        print("\n--- Cart Items ---")
        for p in self.products:
            p.display()

    def calculate_total(self):
        total = sum(p.price for p in self.products)
        return total


class Order:
    def __init__(self, cart):
        self.cart = cart

    def checkout(self):
        total = self.cart.calculate_total()
        print("\n--- Checkout ---")
        print(f"Total Amount: ₹{total}")
        print("Order placed successfully!")


# Menu-driven program
cart = Cart()

while True:
    print("\n--- Online Shopping Menu ---")
    print("1. Add Product")
    print("2. Remove Product")
    print("3. View Cart")
    print("4. Checkout")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        pid = int(input("Enter Product ID: "))
        name = input("Enter Product Name: ")
        price = float(input("Enter Price: "))
        product = Product(pid, name, price)
        cart.add_product(product)

    elif choice == 2:
        pid = int(input("Enter Product ID to remove: "))
        cart.remove_product(pid)

    elif choice == 3:
        cart.show_cart()

    elif choice == 4:
        order = Order(cart)
        order.checkout()

    elif choice == 5:
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice")
