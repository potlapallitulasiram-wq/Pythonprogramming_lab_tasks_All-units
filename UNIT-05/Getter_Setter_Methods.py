
class Temperature:
    def __init__(self, celsius=0.0):
        self.celsius = celsius  # Invokes setter during initialization

    @property
    def celsius(self):
        """Getter method for temperature in Celsius."""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        """Setter method with validation against absolute zero (-273.15 C)."""
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero (-273.15 C).")
        self._celsius = float(value)

    @property
    def fahrenheit(self):
        """Computed read-only property in Fahrenheit."""
        return round((self._celsius * 9 / 5) + 32, 2)


temp = Temperature(25)
print("Celsius:", temp.celsius)
print("Fahrenheit:", temp.fahrenheit)

temp.celsius = 37.5
print("Updated Celsius:", temp.celsius, "| Fahrenheit:", temp.fahrenheit)

try:
    temp.celsius = -300
except ValueError as err:
    print("Validation error:", err)