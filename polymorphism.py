
class LostItem:
    def __init__(self, name, location):
        self.name = name.lower()
        self.location = location.lower()

    def match_item(self, found_item):
        return False


class Wallet(LostItem):
    def match_item(self, found_item):
        return (
            self.name == found_item.name
            and self.location == found_item.location
        )


class Phone(LostItem):
    def match_item(self, found_item):
        return (
            self.name == found_item.name
            and self.location == found_item.location
        )


class Document(LostItem):
    def match_item(self, found_item):
        return (
            self.name == found_item.name
            and self.location == found_item.location
        )


class OtherItem(LostItem):
    def match_item(self, found_item):
        return self.name in found_item.name or found_item.name in self.name


# Store reports
lost_items = []
found_items = []


def show_menu():
    print("\n===== LOST & FOUND SYSTEM =====")
    print("1. Report Lost Item")
    print("2. Report Found Item")
    print("3. Find Matching Items")
    print("4. Show All Reports")
    print("5. Exit")


def create_item(item_type, name, location):
    item_classes = {
        "1": Wallet,
        "2": Phone,
        "3": Document,
        "4": OtherItem
    }

    return item_classes[item_type](name, location)


def report_lost():
    print("\n--- Report Lost Item ---")

    print("1. Wallet")
    print("2. Phone")
    print("3. Document")
    print("4. Other")

    item_type = input("Choose item type: ")

    if item_type not in ["1", "2", "3", "4"]:
        print("Invalid item type!")
        return

    name = input("Enter item name: ").strip()
    location = input("Where did you lose it? ").strip()

    if not name or not location:
        print("Name and location cannot be empty!")
        return

    item = create_item(item_type, name, location)
    lost_items.append(item)

    print("Lost item reported successfully!")


def report_found():
    print("\n--- Report Found Item ---")

    print("1. Wallet")
    print("2. Phone")
    print("3. Document")
    print("4. Other")

    item_type = input("Choose item type: ")

    if item_type not in ["1", "2", "3", "4"]:
        print("Invalid item type!")
        return

    name = input("Enter found item name: ").strip()
    location = input("Where did you find it? ").strip()

    if not name or not location:
        print("Name and location cannot be empty!")
        return

    item = create_item(item_type, name, location)
    found_items.append(item)

    print("Found item reported successfully!")


def find_matches():
    print("\n--- Matching Results ---")

    if not lost_items or not found_items:
        print("Not enough reports to find matches!")
        return

    match_found = False

    for lost in lost_items:
        for found in found_items:

            # POLYMORPHISM
            if type(lost) == type(found):
                if lost.match_item(found):
                    print("\nPossible Match Found!")
                    print(f"Item: {lost.name}")
                    print(f"Location: {lost.location}")
                    match_found = True

    if not match_found:
        print("No matching items found.")


def show_reports():
    print("\n--- Lost Items ---")

    for item in lost_items:
        print(f"{item.name} | {item.location}")

    print("\n--- Found Items ---")

    for item in found_items:
        print(f"{item.name} | {item.location}")


def main():
    while True:
        show_menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            report_lost()

        elif choice == "2":
            report_found()

        elif choice == "3":
            find_matches()

        elif choice == "4":
            show_reports()

        elif choice == "5":
            print("Thank you for using Lost & Found System!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
