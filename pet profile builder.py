class Pet:
    pass

pet1 = Pet()

class PetProfile:
    species = "Dog"  

    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed

    def show_details(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Breed:", self.breed)
        print("Species:", self.species)

p1 = PetProfile("Bruno", 3, "German Shepherd")
p2 = PetProfile("Coco", 2, "Corgi")

p1.show_details()
p2.show_details()