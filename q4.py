class Thermometer:
    def __init__(self, location, celsius=0.0):
        self.location = location
        self.celsius = celsius

    @property
    def celsius(self):
        return self.__celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero")
        self.__celsius = float(value)

    @property
    def fahrenheit(self):
        return self.__celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5 / 9    # reuses the Celsius rule

    @property
    def in_vaccine_range(self):
        return 2 <= self.__celsius <= 8


def show(t):
    print(f"{t.celsius:.1f} C = {t.fahrenheit:.1f} F, safe: {t.in_vaccine_range}")


t = Thermometer("Mwananyamala vaccine fridge", 5)
show(t)
t.fahrenheit = 50
show(t)
t.celsius = 3.5
show(t)

try:
    t.celsius = -300
except ValueError as e:
    print(f"Rejected celsius=-300: {e}")
try:
    t.fahrenheit = -500
except ValueError as e:
    print(f"Rejected fahrenheit=-500: {e}")
print(f"Still {t.celsius} C")
