# CB 1st Making Classes

class Character:
    def __init__(self,name,species,age,level,char_class):
        self.name = name
        self.species = species
        self.age = age
        self.level = level
        self.char_class = char_class

    def __str__(self):
        return f"{self.name} is a Level {self.level} {self.species} {self.char_class}. They are {self.age} years old."

    def level_up(self):
        self.level += 1
        print(f"{self.name} has gained a level! They are now level {self.level}.")


new_character = Character("Joe Bob","Human",35,2,"Fighter")

print("This is a Character class object, and I am using the __str__ method I built for it to print it.")
print(new_character)

print("Using a level up method I put in the Character class to increment Joe Bob's level.")

new_character.level_up()

print(new_character)

