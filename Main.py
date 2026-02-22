from animal import Animal
from enclosure import Enclosure
from zoo import Zoo

def main():

    # Create Zoo
    myZoo = Zoo("City Zoo", 25.00)

    # Create Enclosures
    savanna = Enclosure("Savanna Habitat", "Large open grassland.")
    jungle = Enclosure("Jungle Habitat", "Dense tropical rainforest.")
    arctic = Enclosure("Arctic Habitat", "Cold icy environment.")

    

    lion = Animal("Lion", "Lions live in prides.")
    elephant = Animal("Elephant", "Elephants have amazing memory.")
    giraffe = Animal("Giraffe", "Giraffes have long tongues.")
    zebra = Animal("Zebra", "Each zebra has unique stripes.")

    tiger = Animal("Tiger", "Tigers have striped skin.")
    panda = Animal("Panda", "Pandas eat mostly bamboo.")
    monkey = Animal("Monkey", "Monkeys are very intelligent.")

    penguin = Animal("Penguin", "Penguins cannot fly.")
    polarBear = Animal("Polar Bear", "Largest land carnivore.")
    seal = Animal("Seal", "Seals are excellent swimmers.")

   
    # Add animals to enclosures
   

    # Savanna
    savanna.addAnimal(lion)
    savanna.addAnimal(elephant)
    savanna.addAnimal(giraffe)
    savanna.addAnimal(zebra)

    # Jungle 
    jungle.addAnimal(tiger)
    jungle.addAnimal(panda)
    jungle.addAnimal(monkey)

    # Arctic
    arctic.addAnimal(penguin)
    arctic.addAnimal(polarBear)
    arctic.addAnimal(seal)

    # Add enclosures to zoo
    myZoo.addEnclosure(savanna)
    myZoo.addEnclosure(jungle)
    myZoo.addEnclosure(arctic)

    # Print everything
    print(myZoo)
    print()

    for enclosure in myZoo.getEnclosures():
        print(enclosure)
        print()

if __name__ == "__main__":
    main()
