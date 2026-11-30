
class Property:
    def __init__(self, title, location, area, price, owner):
        # Public Attributes
        self.title = title
        self.location = location

        # Protected Attributes
        self._area = area
        self._status = "Available"

        # Private Attributes
        self.__price = price
        self.__owner = owner

    # Getter for private price
    def get_price(self):
        return self.__price

    # Setter for private price
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
            print("Property price updated successfully!")
        else:
            print("Invalid price! Price must be greater than zero.")

    # Getter for private owner
    def get_owner(self):
        return self.__owner

    # Setter for property status
    def set_status(self, new_status):
        if new_status in ["Available", "Sold", "Rented"]:
            self._status = new_status
            print("Property status updated successfully!")
        else:
            print("Invalid property status!")

    # Display property information
    def display_info(self):
        print("\n========== PROPERTY DETAILS ==========")
        print(f"Title      : {self.title}")
        print(f"Location   : {self.location}")
        print(f"Area       : {self._area} sqft")
        print(f"Price      : ${self.__price:,.2f}")
        print(f"Owner      : {self.__owner}")
        print(f"Status     : {self._status}")
        print("======================================")


class PropertyManager:
    def __init__(self):
        self.properties = []

    # Add a new property object
    def add_property(self, property_obj):
        self.properties.append(property_obj)
        print("\nProperty added successfully!")

    # Display all properties
    def show_all_properties(self):
        if not self.properties:
            print("\nNo properties available.")
            return

        for property_obj in self.properties:
            property_obj.display_info()

    # Find property by title
    def find_property(self, title):
        for property_obj in self.properties:
            if property_obj.title.lower() == title.lower():
                return property_obj

        return None


# Main Program
def main():
    manager = PropertyManager()

    # Creating Objects
    property1 = Property(
        "Skyline Heights",
        "Uttara, Dhaka",
        1800,
        150000,
        "Rahim Ahmed"
    )

    property2 = Property(
        "Green Valley Villa",
        "Bashundhara, Dhaka",
        2500,
        280000,
        "Karim Hassan"
    )

    # Adding objects to manager
    manager.add_property(property1)
    manager.add_property(property2)

    while True:
        print("\n====== ESTATEVAULT MANAGEMENT ======")
        print("1. View All Properties")
        print("2. Search Property")
        print("3. Update Property Price")
        print("4. Update Property Status")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            manager.show_all_properties()

        elif choice == "2":
            title = input("Enter property title: ")
            property_obj = manager.find_property(title)

            if property_obj:
                property_obj.display_info()
            else:
                print("Property not found!")

        elif choice == "3":
            title = input("Enter property title: ")
            property_obj = manager.find_property(title)

            if property_obj:
                try:
                    new_price = float(input("Enter new price: "))
                    property_obj.set_price(new_price)
                except ValueError:
                    print("Please enter a valid number!")
            else:
                print("Property not found!")

        elif choice == "4":
            title = input("Enter property title: ")
            property_obj = manager.find_property(title)

            if property_obj:
                print("Available | Sold | Rented")
                new_status = input("Enter new status: ")
                property_obj.set_status(new_status)
            else:
                print("Property not found!")

        elif choice == "5":
            print("\nThank you for using EstateVault!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
