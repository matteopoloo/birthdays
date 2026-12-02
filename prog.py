from bdpackage.registry import Person

pers = Person("Giacomo", "15/02/2005")
print(pers.get_name())
print(pers.get_birthday())
pers.set_name("Giacomo Rossi")
pers.set_birthday("15/02/2006")
print(pers.get_name())
print(pers.get_birthday())

p=Person("Albert Einstein", "03/14/1879")
print(p)
