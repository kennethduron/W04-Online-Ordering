from Address import Address
from Customer import Customer
from Product import Product
from Order import Order

# -----------------------------
# Create Address objects
# -----------------------------
address1 = Address("123 Main St", "New York", "NY", "USA")
address2 = Address("456 Queen St", "Toronto", "ON", "Canada")

# -----------------------------
# Create Customer objects
# -----------------------------
customer1 = Customer("Alice Johnson", address1)
customer2 = Customer("Bob Smith", address2)

# -----------------------------
# Create Product objects
# -----------------------------
product1 = Product("Laptop", "P1001", 999.99, 1)
product2 = Product("Mouse", "P1002", 25.50, 2)
product3 = Product("Keyboard", "P1003", 45.00, 1)
product4 = Product("Monitor", "P1004", 150.00, 2)

# -----------------------------
# Create Orders
# -----------------------------
order1 = Order(customer1)
order1.add_product(product1)
order1.add_product(product2)

order2 = Order(customer2)
order2.add_product(product3)
order2.add_product(product4)

orders = [order1, order2]

# -----------------------------
# Display order info
# -----------------------------
for order in orders:
    print(order.get_packing_label())
    print(order.get_shipping_label())
    print(f"Total Cost: ${order.get_total_cost():.2f}")
    print("-" * 40)

    
