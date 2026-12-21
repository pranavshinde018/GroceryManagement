
from collections import deque
import time

# Data Structures
products = {}
product_codes = set()
orders = deque()
history = []
categories = {"Grocery": {}}


# Linked List
class Node:
    def __init__(self, code):
        self.code = code
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = self.tail = None

    def append(self, code):
        node = Node(code)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def display(self):
        current = self.head
        if current is None:
            print("Linked list is empty.")
            return

        print("HEAD", end="")
        while current:
            print(" -> " + products[current.code]["name"], end="")
            current = current.next
        print(" -> None")


# Input Validation
def get_number(message, minimum=0):
    while True:
        try:
            n = int(input(message))
            if n < minimum:
                print("Please enter a valid number.  kg")
            else:
                return n
        except ValueError:
            print("Invalid input! Enter an integer.")


# 1. Add Product
def add_product():
    print("\n========== ADD PRODUCT ==========")
    code = input("Enter product code: ").strip().upper()

    if not code:
        print("Product code cannot be blank.")
        return
    if code in product_codes:
        print("Product code already exists!")
        return

    name = input("Enter product name: ").strip()
    if not name:
        print("Product name cannot be blank.")
        return

    quantity = get_number("Enter stock quantity: ")
    category = input("Enter product category: ").strip().title()

    if not category:
        print("Category cannot be blank.")
        return

    products[code] = {
        "name": name,
        "quantity": quantity,
        "category": category
    }

    product_codes.add(code)
    categories["Grocery"].setdefault(category, []).append(code)

    print("\nProduct added successfully!")


# 2. Display Products
def display_products():
    print("\n========== ALL PRODUCTS ==========")

    if not products:
        print("No products available.")
        return

    print(f"{'Code':<12}{'Name':<20}{'Quantity':<12}Category")
    print("-" * 60)

    for code, p in products.items():
        print(f"{code:<12}{p['name']:<20}{p['quantity']:<12}{p['category']}")


# 3. Search Product
def search_product():
    print("\n========== SEARCH PRODUCT ==========")
    code = input("Enter product code: ").strip().upper()
    p = products.get(code)

    if p is None:
        print("Product not found!")
        return

    print("\nProduct found!")
    print("Code:", code)
    print("Name:", p["name"])
    print("Quantity:", p["quantity"])
    print("Category:", p["category"])

    history.append(code)


# 4. Add Order
def add_order():
    print("\n========== ADD ORDER ==========")
    code = input("Enter product code: ").strip().upper()

    if code not in products:
        print("Product not found!")
        return

    quantity = get_number("Enter order quantity: ", 1)

    if quantity > products[code]["quantity"]:
        print("Insufficient stock! Order not accepted.")
        return

    orders.append({"code": code, "quantity": quantity})

    print("\nOrder added successfully!")
    print("Product:", products[code]["name"])
    print("Quantity:", quantity)


# 5. Process Order
def process_order():
    print("\n========== PROCESS ORDER ==========")

    if not orders:
        print("No pending orders.")
        return

    order = orders.popleft()
    code, quantity = order["code"], order["quantity"]
    p = products.get(code)

    if p and p["quantity"] >= quantity:
        p["quantity"] -= quantity
        print("\nOrder processed successfully!")
        print("Product:", p["name"])
        print("Quantity:", quantity)
        print("Remaining stock:", p["quantity"])
    else:
        print("Order could not be fulfilled!")
        print("Insufficient stock at processing time.")
        print("No stock deducted.")

    print("Pending orders:", len(orders))


# 6. Pending Orders
def view_orders():
    print("\n========== PENDING ORDERS ==========")

    if not orders:
        print("No pending orders.")
        return

    for i, order in enumerate(orders, 1):
        code = order["code"]
        name = products.get(code, {}).get("name", "Unknown product")
        print(f"Order {i}: {code} | {name} | {order['quantity']} units")


# 7. Search History
def view_history():
    print("\n========== SEARCH HISTORY ==========")

    if not history:
        print("Search history is empty.")
        return

    for code in reversed(history):
        if code in products:
            print(f"{code} - {products[code]['name']}")


# 8. Previous Product
def previous_product():
    print("\n========== PREVIOUS PRODUCT ==========")

    if len(history) < 2:
        print("No previous product available.")
        return

    history.pop()
    code = history[-1]

    if code in products:
        print("Previous product:")
        print(code, "-", products[code]["name"])
    else:
        print("Previous product is no longer available.")


# 9. Display Linked List
def display_linked_list():
    print("\n========== LINKED LIST ==========")
    linked = LinkedList()

    for code in products:
        linked.append(code)

    linked.display()


# 10. Display Categories
def display_categories():
    print("\n========== GROCERY CATEGORY TREE ==========")

    if not categories["Grocery"]:
        print("Category tree is empty.")
        return

    print("Grocery")

    for category, codes in categories["Grocery"].items():
        print("  |--", category)

        if not codes:
            print("      (No products)")

        for code in codes:
            if code in products:
                print("      |--", products[code]["name"])


# 11. Performance Test
def performance_test():
    print("\n========== PERFORMANCE TEST ==========")
    print("Comparing Dictionary Lookup and Linear Search")

    searches = 1000

    for size in [100, 1000, 10000]:
        data = {
            f"P{i:05d}": {"code": f"P{i:05d}"}
            for i in range(size)
        }
        records = list(data.values())
        target = f"P{size - 1:05d}"

        start = time.perf_counter()
        for _ in range(searches):
            data.get(target)
        dictionary_time = (time.perf_counter() - start) / searches

        start = time.perf_counter()
        for _ in range(searches):
            for record in records:
                if record["code"] == target:
                    break
        linear_time = (time.perf_counter() - start) / searches

        print("\nRecords:", size)
        print("Target:", target)
        print("Dictionary average:", f"{dictionary_time:.10f} seconds")
        print("Linear search average:", f"{linear_time:.10f} seconds")

    print("\nPerformance test completed.")
    print("Real product data was not modified.")


# Main Menu
def main():
    print("\nGrocery Shop System Started Successfully!")

    while True:
        print("\n" + "=" * 45)
        print("       GROCERY SHOP MANAGEMENT SYSTEM")
        print("=" * 45)

        menu = [
            "Add Product", "Display Products", "Search Product",
            "Add Order", "Process Order", "Pending Orders",
            "View Search History", "Previous Product",
            "Display Linked List", "Display Categories",
            "Performance Test", "Exit"
        ]

        for i, item in enumerate(menu, 1):
            print(f"{i}. {item}")

        print("=" * 45)
        choice = input("Enter your choice (1-12): ").strip()

        

        if choice.isdigit() and 1 <= int(choice) <= 11:
            function[int(choice) - 1]()

        elif choice == "12":
            print("\nThank you for using Grocery Shop System!")
            print("Program closed successfully.")
            break

        else:
            print("\nInvalid choice! Please select between 1 and 12.")


if __name__ == "__main__":
    main()
