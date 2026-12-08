
# Online Shopping Cart - Portfolio Project
class ItemToPurchase:
    def __init__(self):
        self.item_name = "none"
        self.item_price = 0.0
        self.item_quantity = 0

    def print_item_cost(self):
        item_total = self.item_price * self.item_quantity
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price:.2f} = ${item_total:.2f}")

while True:
    customer_name = input("Enter your name: ")
    if customer_name.replace(" ", "").isalpha():
        break
    else:
        print("Please enter letters only.")

print("Welcome to the shopping cart,", customer_name)
cart_items = []
while True:
    item_name = input("Enter item name (or quit): ")
    if item_name.lower() == "quit":
        break

    item = ItemToPurchase()
    item.item_name = item_name

    while True:
        try:
            item.item_price = float(input("Enter item price: $"))
            if item.item_price < 0:
                print("Price cannot be negative.")
            else:
                break
        except ValueError:
            print("Please enter a valid number.")
    while True:
        try:
            item.item_quantity = int(input("Enter item quantity: "))
            if item.item_quantity <= 0:
                print("Quantity must be greater than zero.")
            else:
                break
        except ValueError:
            print("Please enter a valid whole number.")
    cart_items.append(item)

combined_total = 0
print("TOTAL COST")
for item in cart_items:
    item.print_item_cost()
    combined_total = combined_total + (item.item_price * item.item_quantity)   
print(f"Total: ${combined_total:.2f}")
