from Address import Address

class Customer:
    def __init__(self, name, address):
        self._name = name
        self._address = address  # Address object

    def get_name(self):
        return self._name

    def get_address(self):
        return self._address
