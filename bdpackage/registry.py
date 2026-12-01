class Person: 
    """ This class represents a person ."""
    def __init__ (self , name , birthday):
        self.__name = name
        self.__birthday = birthday

    def work ( self ):
        print (f"{ self.name } works as a { self.profession }")

harry = Person (" Harry ", " Software Engineer ")
harry.work ()