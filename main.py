class FoodOrder:
    def __init__(self, tax_rate=0.05):
        self.menu = {
            1: ("Dosa", 60.0),
            2: ("Idli", 40.0),
            3: ("Biryani", 180.0),
            4: ("Filter Coffee", 30.0),
            5: ("Paneer Tikka", 150.0),
        }
        self.tax_rate = tax_rate
        self.cart = []

    def add_item(self, item_id, qty):
        if item_id not in self.menu:
            print(f"Skipping invalid item ID: {item_id}")
            return
        if qty <= 0:
            print(f"Skipping invalid quantity: {qty}")
            return
        name, price = self.menu[item_id]
        self.cart.append((name, price, qty))

    def print_bill(self):
        print("=== QuickBite Receipt ===")
        subtotal = 0.0
        for name, price, qty in self.cart:
            line_total = price * qty
            subtotal += line_total
            print(f"{name:<15} x{qty:<2}  Rs.{line_total:.2f}")

        tax = round(subtotal * self.tax_rate, 2)
        total = subtotal + tax
        print("-" * 32)
        print(f"Subtotal:           Rs.{subtotal:.2f}")
        print(f"GST (5%):           Rs.{tax:.2f}")
        print(f"Total Payable:      Rs.{total:.2f}")


if __name__ == "__main__":
    order = FoodOrder()
    sample_items = [(1, 2), (3, 1), (4, 2)]
    for item_id, qty in sample_items:
        order.add_item(item_id, qty)
    order.print_bill()
    
