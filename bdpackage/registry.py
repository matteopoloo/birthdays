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

pers = Person("Giacomo", "15/02/2005")
print(pers.get_name())
print(pers.get_birthday())
pers.set_name("Giacomo Rossi")
pers.set_birthday("15/02/2006")
print(pers.get_name())
print(pers.get_birthday())
