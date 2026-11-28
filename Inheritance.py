
class Appliance:

    def __init__(self, name, power):
        self.name = name
        self.power = power


    def calculate_energy(self, hours):
        return (self.power * hours) / 1000

    def calculate_bill(self, hours, rate):
        units = self.calculate_energy(hours)
        return units * rate

    def usage_tip(self):
        return "Use electricity wisely."

class AirConditioner(Appliance):

    def __init__(self):
        super().__init__("Air Conditioner", 1500)

    def usage_tip(self):
        return "Set temperature between 24-26 C."


class CeilingFan(Appliance):

    def __init__(self):
        super().__init__("Ceiling Fan", 75)

    def usage_tip(self):
        return "Turn off the fan when leaving the room."

class Refrigerator(Appliance):

    def __init__(self):
        super().__init__("Refrigerator", 200)

    def usage_tip(self):
        return "Avoid opening the refrigerator frequently."

def energy_estimator():

    appliances = {
        "1": AirConditioner(),
        "2": CeilingFan(),
        "3": Refrigerator()
    }

    print("\n===== SMART HOME ENERGY ESTIMATOR =====")
    print("1. Air Conditioner")
    print("2. Ceiling Fan")
    print("3. Refrigerator")

    choice = input("\nSelect an appliance: ")

    if choice not in appliances:
        print("Invalid selection!")
        return

    appliance = appliances[choice]

    try:
        hours = float(input("Daily usage hours: "))
        rate = float(input("Electricity rate per unit (BDT): "))

        if hours <= 0 or hours > 24 or rate <= 0:
            print("Please enter valid positive values!")
            return

    except ValueError:
        print("Please enter valid numbers!")
        return

    daily_units = appliance.calculate_energy(hours)
    monthly_units = daily_units * 30

    daily_bill = appliance.calculate_bill(hours, rate)
    monthly_bill = daily_bill * 30

    print("\n===== ENERGY REPORT =====")
    print("Appliance:", appliance.name)
    print("Power:", appliance.power, "Watts")
    print("Daily Energy:", round(daily_units, 2), "kWh")
    print("Monthly Energy:", round(monthly_units, 2), "kWh")
    print("Daily Cost: BDT", round(daily_bill, 2))
    print("Monthly Cost: BDT", round(monthly_bill, 2))
    print("Energy Tip:", appliance.usage_tip())


if __name__ == "__main__":
    energy_estimator()
