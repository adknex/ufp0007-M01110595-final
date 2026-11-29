from models import ArduinoKit, Laptop


def get_sample_equipment():
    equipment = []

    equipment.append(Laptop("L001", "Study laptop", "Windows"))
    equipment.append(ArduinoKit("A001", "Starter kit", 20))

    return equipment

def show_equipment(items):
    for item in items:
        print(item.get_description())

def find_equipment(items, item_id):
    for item in items:
        if item.get_item_id().lower() == item_id.lower():
            return item

    return None