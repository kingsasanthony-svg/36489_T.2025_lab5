class Patient:
    def __init__(self, name, weight_kg, height_m):
        self.__name = name
        self.weight_kg = weight_kg      # uses the setter
        self.__height_m = height_m

    @property
    def name(self):
        return self.__name              # read-only

    @property
    def weight_kg(self):
        return self.__weight_kg

    @weight_kg.setter
    def weight_kg(self, value):
        if not 1 <= value <= 300:
            raise ValueError("Weight must be 1 to 300 kg")
        self.__weight_kg = value

    @property
    def bmi(self):
        return round(self.__weight_kg / self.__height_m ** 2, 1)


p = Patient("Baraka", 68, 1.75)
print(f"{p.name} {p.weight_kg} kg, BMI {p.bmi}")
p.weight_kg += 4
print(f"{p.name} {p.weight_kg} kg, BMI {p.bmi}")

for w in (0, 450):
    try:
        p.weight_kg = w
    except ValueError as e:
        print(f"Rejected: {e}")

try:
    p.name = "Juma"
except AttributeError:
    print("name is read-only")

# Property or method?
# balance            -> property: just reads a value, takes no argument, changes nothing.
# deposit(amount)    -> method: it takes an argument and changes the object (an action).
# is_overdrawn       -> property: a computed yes/no answer from current data, no argument.
# formatted_balance  -> property: a computed view of the balance, no argument, no side effect.
# transfer(a, other) -> method: needs arguments and changes two accounts.
# send_sms_alert()   -> method: it does something to the outside world (side effect),
#                       and reading a property must never do that.
