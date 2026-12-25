class Pet:
    print("hi im a pet profile page")
pet_object = Pet()
class PetProfile:
    category = "pet"
    def __init__(self, name, animal_type, age, favourite_food):
        self.name = name
        self.animal_type = animal_type
        self.age = age
        self.favourite_food = favourite_food
pet1 = PetProfile("buddy", "dog", 4, "biscuits")
pet2 = PetProfile("milo", "cat", 3, "fish")
print("buddy is a {}".format(pet1.category))
print("milo is also a {}".format(pet2.category))
print("{} is a {} and is {} years old.".format(pet1.name, pet1.animal_type, pet1.age))
print("{} likes eating {}.".format(pet1.name, pet1.favourite_food)) 
print("{} is a {} and is {} years old.".format(pet2.name, pet2.animal_type, pet2.age))
print("{} likes eating {}.".format(pet2.name, pet2.favourite_food))