class LandParcel:
    def __init__(self, parcel_id, length_m, width_m, rate_per_m2):
        self.parcel_id = parcel_id
        self.length_m = length_m
        self.width_m = width_m
        self.rate_per_m2 = rate_per_m2

    @property
    def area_m2(self):
        return self.length_m * self.width_m

    @property
    def area_ha(self):
        return self.area_m2 / 10000

    @property
    def value(self):
        return self.area_m2 * self.rate_per_m2

    @property
    def size_class(self):
        if self.area_ha < 0.1:
            return "Small plot"
        if self.area_ha < 1:
            return "Medium plot"
        return "Large farm"


def line(p):
    # The sheet's expected output shows 1200 but 10,200, so commas are
    # only used from 10,000 upward.
    a = p.area_m2
    area = f"{a:,}" if a >= 10000 else str(a)
    return (f"{p.parcel_id} {area} {round(p.area_ha, 2)} ha "
            f"TShs {p.value:,} {p.size_class}")


p = LandParcel("KIN/0451", 30, 20, 150000)
print(line(p))
p.length_m = 60
print(line(p))
print(line(LandParcel("KIB/0007", 120, 85, 8000)))

# Why area_m2 is a property and not an attribute set once in __init__:
# an attribute would be calculated only at creation and then go stale when
# length_m or width_m changes (the second line would still show 600).
# A property recalculates on every read, so it can never disagree with
# the length and width, and there is only one source of truth.
