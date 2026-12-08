# Archer Practice

Let's practice some of these class and objects concepts a bit more.

## Assignment

Complete the `Archer` class.

Complete the constructor. It should take the following parameters in order and set them as instance properties:

- `name`
- `health`
- `num_arrows`

Complete the `take_hit` method. It operates on the current archer instance.

- Remove one health from the current archer.
- If the archer's health is zero or less, raise the exception: `{NAME} is dead` where `{NAME}` is the archer's name.

Finish the `shoot` method. It takes an `Archer` instance as its target input.

- If the shooter has no arrows left, raise an exception `{NAME} can't shoot` where `{NAME}` is the shooter's name.
- Otherwise, remove an arrow from the shooter.
- Print `{1} shoots {2}` where `{1}` is the shooter's name and `{2}` is the name of the targeted archer.
- Call the target's `take_hit()` method.

The `shoot` method uses a type hint with a forward reference. Python resolves the string `"Archer"` after defining the class, so the method can refer to another `Archer`.
