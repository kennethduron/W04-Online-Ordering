class Order:
    def __init__(self, customer):
        self._customer = customer      # Customer object
        self._products = []            # List of Product objects

    def add_product(self, product):
        self._products.append(product)

    def get_total_cost(self):
        total = sum(product.get_total_price() for product in self._products)
        # Shipping: $5 if outside USA
        if not self._customer.get_address().is_in_usa():
            total += 5
        return total

    def get_packing_label(self):
        """Return list of products with quantities"""
        label = "Packing Label:\n"
        for product in self._products:
            label += f" - {product.get_name()} (Quantity: {product.get_quantity()})\n"
        return label

    def get_shipping_label(self):
        """Return customer name and full address"""
        customer = self._customer
        address = customer.get_address()
        return f"Shipping Label:\n{customer.get_name()}\n{address.get_full_address()}"
