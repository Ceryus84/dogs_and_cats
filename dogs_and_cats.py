"""
Aidan Butcher
CS 3450 - Algorithms & Data Structures
Simple Dog and Cat class implementations for in-class demonstration.
"""

from random import choice, randint


class Dog():
    """Dog class that has a name and age."""
    def __init__(self, name: str, age: int):
        self.__name = name
        self.__age = int(age)

    def speak(self) -> None:
        """Dog barks"""
        print("Woof!")

    def get_name(self) -> None:
        """Prints the name of the dog."""
        print(f"My name is {self.__name}!")

    def get_age(self) -> None:
        """Prints the age of the dog."""
        print(f"I am {self.__age} years old!")


class Cat():
    """Cat class that has a name and age."""
    def __init__(self, name: str, age: int):
        self.__name = name
        self.__age = int(age)

    def speak(self) -> None:
        """Cat meows"""
        print("Meow.")

    def get_name(self) -> None:
        """Prints the name of the cat."""
        print(f"My name is {self.__name}.")

    def get_age(self) -> None:
        """Prints the age of the cat."""
        print(f"I am {self.__age} years old.")


dog_names = ["Borg", "Nala", "Kali", "Power", "God"]
cat_names = ["Tofu", "Puma", "Mourka", "Sylvester", "Lucifer"]
animal_list = []

for i in range(6):
    d_or_c = randint(0, 1)
    if d_or_c:
        dog = Dog(choice(dog_names), randint(1, 10))
        animal_list.append(dog)
    else:
        cat = Cat(choice(cat_names), randint(1, 10))
        animal_list.append(cat)
    # print(d_or_c)

for animal in animal_list:
    animal.get_name()
    animal.get_age()
    animal.speak()

