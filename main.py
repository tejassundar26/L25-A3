class Parrot:

    species = "bird"

    def __init__(self, name, age):
        self.name = name
        self.age = age

Kai = Parrot("Kai", 54)
Leon = Parrot("Woo" , 42)
print("Kai is a {}".format(Kai.species))
print("Leon is also a {}".format(Leon.species))

print("{} is {} years old".format( Kai.name, Kai.age))
print("{} is {} years old".format( Leon.name, Leon.age))