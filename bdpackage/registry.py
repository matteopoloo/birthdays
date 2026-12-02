class Person: 
    """ This class represents a person ."""
    def __init__ (self , name , birthday):
        self.__name = name
        self.__birthday = birthday

    def get_name(self):
        return self.__name

    def get_birthday(self):
        return self.__birthday

    def set_name(self, name):
        self.__name = name
    
    def set_birthday(self, birthday):
        self.__birthday = birthday

    def __str__(self):
        return self.get_name() + "'s birthday is " + str(self.get_birthday())


class VIPContact(Person):
    def __init__(self, name, birthday, notes):
        super().__init__ (name, birthday)
        self.notes= notes

    def get_notes(self):
        return self.__notes

    def set_notes(self, notes):
        self.__name = notes
    
    def __str__(self):
        return self.get_name() + "'s birthday is " + str(self.get_birthday()) + ". | Notes: " + self.get_notes()