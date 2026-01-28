class Address:
    def __init__(self, street, city, state, country):
        self._street = street
        self._city = city
        self._state = state
        self._country = country

    def is_in_usa(self):
        """Check if address is in the USA"""
        return self._country.lower() == "usa"

    def get_full_address(self):
        """Return the full address as a string"""
        return f"{self._street}, {self._city}, {self._state}, {self._country}"
