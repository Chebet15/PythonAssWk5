"""
Assignment 1: Design Your Own Class & Polymorphism Challenge
Description: 
This program demonstrates object-oriented programming concepts in Python.
Activity 1: Create a Smartphone class with attributes, methods, and inheritance.
Activity 2: Demonstrate polymorphism with Vehicles having a move() method.
"""

# --------------------------
# Activity 1: Design Your Own Class
# --------------------------

# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    def call(self, number):
        print(f"{self.model} is calling {number} ")

    def browse(self, website):
        print(f"{self.model} is browsing {website} ")

    def __str__(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage and {self.battery}mAh battery"

# Subclass demonstrating inheritance and polymorphism
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    # Overriding browse method (polymorphism)
    def browse(self, website):
        print(f"{self.model} is gaming online on {website} 🎮")

    def play_game(self, game):
        print(f"{self.model} is playing {game} with {self.cooling_system} cooling system ")

# Create objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256, 4000)
phone2 = GamingPhone("ASUS", "ROG Phone 6", 512, 6000, "Liquid Cooling")

# Test methods
print("----- Activity 1: Smartphones -----\n")
print(phone1)
phone1.call("0712345678")
phone1.browse("www.google.com")

print("\n" + str(phone2))
phone2.call("0798765432")
phone2.browse("www.onlinegame.com")
phone2.play_game("Call of Duty Mobile")

# --------------------------
# Activity 2: Polymorphism Challenge
# --------------------------

# Base class
class Vehicle:
    def move(self):
        pass  # Abstract method

# Subclasses with polymorphism
class Car(Vehicle):
    def move(self):
        print("Driving on the road ")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ")

class Boat(Vehicle):
    def move(self):
        print("Sailing on water ")

# Test polymorphism
print("\n----- Activity 2: Vehicles -----\n")
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
