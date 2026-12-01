class Person: 
    """ This class represents a person ."""
    def __init__ (self , name , birthday):
        self.__name = name
        self.__birthday = birthday

    def get_name(self):
        return self.__name

    def get_birthday(self):
        return self.__birthday