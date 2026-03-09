class parrot:
    species="bird"
    def __init__(self, name, age):
        self.name=name
        self.age=age

blu=parrot("Blu",10)
rio=parrot("Rio",10)
print("Blu is a {}".format(blu.species))
print("Blu is {} years old".format(blu.age))
print("Rio is also a {}".format(rio.species))
print("Rio is {} years old".format(rio.age))
