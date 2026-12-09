def main() -> None:

    brawler_01 =  Brawler("Aragorn",4,4)
    brawler_02 =  Brawler("Gimli", 2,7)
    brawler_03 =  Brawler("Legolas",7, 7)
    brawler_04 =  Brawler("Frodo",3,2)

    fight(brawler_01, brawler_02)
    fight(brawler_03, brawler_04)


# don't touch below this line


class Brawler:
    def __init__(self, name: str, speed: int, strength: int) -> None:
        self.name = name
        self.speed = speed
        self.strength = strength
        self.power = speed * strength


def fight(attacker: Brawler, defender: Brawler) -> None:
    print(f"{attacker.name}: {attacker.power} power")
    print(f"{defender.name}: {defender.power} power")
    if attacker.power > defender.power:
        print(f"{attacker.name} wins!")
    elif attacker.power < defender.power:
        print(f"{defender.name} wins!")
    else:
        print("It's a tie!")
    print("---------------------------------")


main()
