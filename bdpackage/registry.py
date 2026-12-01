class Person: 
    """ This class represents a person ."""
    def __init__ (self , name , profession ):
        self.name = name
        self.profession = profession

    def work ( self ):
        print (f"{ self.name } works as a { self.profession }")

harry = Person (" Harry ", " Software Engineer ")
harry.work ()