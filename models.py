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