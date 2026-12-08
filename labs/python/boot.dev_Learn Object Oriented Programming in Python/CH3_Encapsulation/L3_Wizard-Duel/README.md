# Wizard Duel

Let's have ourselves a Wizard's duel.

## Assignment

Complete the following methods on the `Wizard` class:

`get_fireballed()` should:

- Reduce the `fireball_damage` by the wizard's `__stamina`
- Reduce the wizard's `health` by the resulting `fireball_damage`

`drink_mana_potion()` should:

- Increase the `potion_mana` by the wizard's `__intelligence`
- Increase the wizard's `mana` by the resulting `potion_mana`

Both methods operate directly on the instance of the class (`self`). They take one input and return no values explicitly.
