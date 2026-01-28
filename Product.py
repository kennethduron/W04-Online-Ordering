class Product:
    def __init__(self, name, product_id, price, quantity):
        self._name = name
        self._product_id = product_id
        self._price = price
        self._quantity = quantity

    def get_total_price(self):
        """Calculate total price for this product"""
        return self._price * self._quantity

    def get_name(self):
        return self._name

    def get_quantity(self):
        return self._quantity
