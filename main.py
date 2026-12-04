
import csv
from models import ArduinoKit, Laptop




def get_sample_equipment():
    equipment = []

    equipment.append(Laptop("L001", "Study laptop", "Windows"))
    equipment.append(ArduinoKit("A001", "Starter kit", 20))

    return equipment


def save_equipment(items):
    with open("loans.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["type", "item_id", "name", "details", "available"])

        for item in items:
            if isinstance(item, Laptop):
                item_type = "Laptop"
                details = item.get_operating_system()
            else:
                item_type = "ArduinoKit"
                details = item.get_component_count()

            writer.writerow([
                item_type,
                item.get_item_id(),
                item.get_name(),
                details,
                item.get_available()
            ])

def load_equipment():
    equipment = []

    try:
        with open("loans.csv", "r", newline="") as file:
            reader = csv.reader(file)
            next(reader)

            for row in reader:
                item_type = row[0]
                item_id = row[1]
                name = row[2]
                details = row[3]
                available = row[4]

                if item_type == "Laptop":
                    item = Laptop(item_id, name, details)
                else:
                    item = ArduinoKit(item_id, name, int(details))

                if available == "False":
                    item.lend()

                equipment.append(item)

    except FileNotFoundError:
        return []

    return equipment

def add_equipment(items, new_item):
    items.append(new_item)
    return True


def add_laptop_from_user(items):
    item_id = input("Enter laptop ID: ").strip()
    name = input("Enter laptop name: ").strip()
    operating_system = input("Enter operating system: ").strip()

    if item_id == "" or name == "" or operating_system == "":
        print("Please fill in all fields.")
        return

    new_laptop = Laptop(item_id, name, operating_system)
    add_equipment(items, new_laptop)
    print("Laptop added.")



def add_arduino_from_user(items):
    item_id = input("Enter Arduino kit ID: ").strip()
    name = input("Enter kit name: ").strip()

    if item_id == "" or name == "":
        print("Please fill in all fields.")
        return

    try:
        component_count = int(input("Enter number of components: "))
    except ValueError:
        print("Please enter a whole number.")
        return

    if component_count < 1:
        print("Component count must be at least 1.")
        return

    new_kit = ArduinoKit(item_id, name, component_count)
    add_equipment(items, new_kit)
    print("Arduino kit added.")

def show_equipment(items):
    for item in items:
        if item.get_available():
            status = "Available"
        else:
            status = "On loan"

        print(item.get_item_id(), "-", item.get_description(), "-", status)

def find_equipment(items, item_id):
    for item in items:
        if item.get_item_id().lower() == item_id.lower():
            return item

    return None




def main():
    equipment = load_equipment()

    if len(equipment) == 0:
     equipment = get_sample_equipment()

    while True:
        print("\nLab Equipment Loans")
        print("1. View equipment")
        print("2. Add laptop")
        print("3. Add Arduino kit")
        print("4. Search equipment")
        print("5. Lend equipment")
        print("6. Return equipment")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_equipment(equipment)

        elif choice == "2":
            add_laptop_from_user(equipment)


        elif choice == "3":
            add_arduino_from_user(equipment)


        elif choice == "4":
            item_id = input("Enter item ID to search: ")
            found = find_equipment(equipment, item_id)

            if found is None:
                print("No equipment found.")
            else:
                print(found.get_item_id(), "-", found.get_description())


        elif choice == "5":
            item_id = input("Enter item ID to lend: ")
            found = find_equipment(equipment, item_id)

            if found is None:
                print("No equipment found.")
            elif found.lend():
                print("Equipment lent.")
            else:
                print("That item is already on loan.")


        elif choice == "6":
            item_id = input("Enter item ID to return: ")
            found = find_equipment(equipment, item_id)

            if found is None:
                print("No equipment found.")
            elif found.return_item():
                print("Equipment returned.")
            else:
                print("That item is already available.")

        elif choice == "0":
            save_equipment(equipment)
            print("Equipment saved.")
            print("Goodbye")
            break
        else:
            print("Please enter 1, 2, 3, 4, 5, 6 or 0.")


if __name__ == "__main__":
    main()