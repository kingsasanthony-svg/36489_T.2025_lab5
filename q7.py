class Shipment:
    STATUSES = ["Packed", "In transit", "Delivered"]

    def __init__(self, tracking_no, weight_kg):
        self.tracking_no = tracking_no
        self.weight_kg = weight_kg
        self.__status = Shipment.STATUSES[0]
        self.__history = [self.__status]

    @property
    def weight_kg(self):
        return self.__weight_kg

    @weight_kg.setter
    def weight_kg(self, value):
        if not 0 < value <= 30:
            raise ValueError("Weight must be over 0 and at most 30 kg")
        self.__weight_kg = value

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value):
        if value not in Shipment.STATUSES:
            raise ValueError(f"Unknown status: {value}")
        current = Shipment.STATUSES.index(self.__status)
        if Shipment.STATUSES.index(value) != current + 1:
            raise ValueError(f"Cannot go from {self.__status} to {value}")
        self.__status = value
        self.__history.append(value)

    @property
    def history(self):
        return " -> ".join(self.__history)

    @property
    def cost(self):
        return 5000 + 1500 * max(0, self.__weight_kg - 1)


s = Shipment("TZ-778201", 4.5)
print(f"{s.tracking_no} {s.weight_kg} kg TShs {s.cost:,.0f} {s.status}")

for new in ("Delivered", "In transit", "Lost", "Packed", "Delivered"):
    try:
        s.status = new
        print(f"Status: {s.status}")
    except ValueError as e:
        print(f"Rejected: {e}")

try:
    s.weight_kg = 45
except ValueError as e:
    print(f"Rejected: {e}")

print(s.history)
