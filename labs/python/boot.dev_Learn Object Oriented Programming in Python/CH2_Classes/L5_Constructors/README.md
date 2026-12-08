# Constructors

It's rare in the real world to see a class that defines properties like this (as we did):

```py
class Soldier:
    name: str = "Legolas"
    armor: int = 2
    num_weapons: int = 2
```

A constructor is (usually) better. It's a specific method on a class called `__init__` that is called automatically when you create a new instance of a class.

So, using a constructor, the code from above would look like this:

```py
class Soldier:
    def __init__(self) -> None:
        self.name = "Legolas"
        self.armor = 2
        self.num_weapons = 2
```

Not only is this safer (we'll talk about why later), but it also allows us to make the starting property values configurable:

```py
class Soldier:
    def __init__(self, name: str, armor: int, num_weapons: int) -> None:
        self.name = name
        self.armor = armor
        self.num_weapons = num_weapons

soldier_one = Soldier("Legolas", 2, 10)
print(soldier_one.name)
# prints "Legolas"

print(soldier_one.armor)
# prints "2"

print(soldier_one.num_weapons)
# prints "10"

soldier_two = Soldier("Gimli", 5, 1)
print(soldier_two.name)
# prints "Gimli"

print(soldier_two.armor)
# prints "5"

print(soldier_two.num_weapons)
# prints "1"
```

## Assignment

Add a constructor to the `Wall` class.

It should take `depth`, `height` and `width` as parameters, in that order, and set them as instance properties.

Compute an additional property called `volume`. Volume is the `depth` times `height` times `width`.
