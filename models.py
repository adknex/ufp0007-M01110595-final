class Equipment:
    def __init__(self, item_id, name):
        if item_id == "":
            raise ValueError("Item ID cannot be empty.")

        if name == "":
            raise ValueError("Item name cannot be empty.")

        self.__item_id = item_id
        self.__name = name
        self.__available = True

    def get_item_id(self):
        return self.__item_id

    def get_name(self):
        return self.__name

    def get_available(self):
        return self.__available

    def lend(self):
        if self.__available == False:
            return False

        self.__available = False
        return True

    def return_item(self):
        if self.__available == True:
            return False

        self.__available = True
        return True
    
    def get_description(self):
        return self.get_name()


class Laptop(Equipment):
    def __init__(self, item_id, name, operating_system):
        super().__init__(item_id, name)

        if operating_system == "":
            raise ValueError("Operating system cannot be empty.")

        self.__operating_system = operating_system

    def get_description(self):
        return f"{self.get_name()} (Laptop, {self.__operating_system})"

    def get_operating_system(self):
        return self.__operating_system


class ArduinoKit(Equipment):
    def __init__(self, item_id, name, component_count):
        super().__init__(item_id, name)

        if component_count < 1:
            raise ValueError("Component count must be at least 1.")

        self.__component_count = component_count

    def get_description(self):
        return f"{self.get_name()} (Arduino kit, {self.__component_count} components)"

    def get_component_count(self):
        return self.__component_count