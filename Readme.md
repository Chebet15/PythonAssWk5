# Assignment 1: Design Your Own Class & Polymorphism Challenge 

## Overview
This project demonstrates **object-oriented programming (OOP)** concepts in Python, including:
- Classes and objects
- Constructors
- Inheritance
- Polymorphism
- Method overriding

It consists of **two activities**: designing your own class and exploring polymorphism.

---

## Activity 1: Design Your Own Class

**Objective:** Create a class to represent a real-world object.

- **Class:** `Smartphone`
  - **Attributes:** `brand`, `model`, `storage`, `battery`
  - **Methods:** `call()`, `browse()`, `__str__()`
- **Subclass:** `GamingPhone` (inherits from `Smartphone`)
  - **Additional Attribute:** `cooling_system`
  - **Overridden Method:** `browse()` (demonstrates polymorphism)
  - **New Method:** `play_game()`

**Example Usage:**
```python
phone = Smartphone("Samsung", "Galaxy S23", 256, 4000)
phone.call("0712345678")
phone.browse("www.google.com")

gaming_phone = GamingPhone("ASUS", "ROG Phone 6", 512, 6000, "Liquid Cooling")
gaming_phone.browse("www.onlinegame.com")
gaming_phone.play_game("Call of Duty Mobile")

# Activity 2: Polymorphism Challenge 

## Overview
This activity demonstrates **polymorphism** in Python—where the same method can behave differently depending on the object that calls it.

- **Base Class:** `Vehicle`  
- **Subclasses:** `Car`, `Plane`, `Boat`  
- **Method:** `move()`  

Each subclass overrides `move()` to show a unique behavior, demonstrating how polymorphism works in OOP.

---

## Classes and Methods

- **Vehicle (Base Class)**
  - `move()`: Abstract method intended to be overridden by subclasses.

- **Car (Subclass of Vehicle)**
  - Overrides `move()` → Prints `"Driving on the road "`

- **Plane (Subclass of Vehicle)**
  - Overrides `move()` → Prints `"Flying in the sky "`

- **Boat (Subclass of Vehicle)**
  - Overrides `move()` → Prints `"Sailing on water "`

---

## Example Usage

```python
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()

# How to Clone

- Clone the repository from GitHub:

git clone https://github.com/Chebet15/PythonAssWk5.git


# Navigate to the project folder:

- cd Assignment1


#How to run the Python program:

- python assignment1.py