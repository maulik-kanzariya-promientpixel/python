class User:
    def __init__(self, name, health=100, power=100):
        self.name = name
        self.health = health
        self.power = power
        self.isAlive = True

    def gotAttacked(self, number):
        self.health -= number
        if self.health <= 0:
            self.health = 0
            self.isAlive = False
            return True
        return False


class Archer(User):
    def __init__(self, name, arrows, power):
        super().__init__(name, health=100, power=power)
        self.arrows = arrows

    def attack(self, user):
        if not self.isAlive:
            print(f"{self.name} is already DEAD!")
            return
        if self.arrows <= 0:
            print(f"{self.name} has no arrows left!")
            return

        print(f"{self.name} shoots an arrow at {user.name}")
        isDead = user.gotAttacked(self.power)
        self.arrows -= 1

        if isDead:
            print(f"{user.name} is DEAD!")


class Wizard(User):
    def __init__(self, name, power):
        super().__init__(name, health=100, power=power)

    def attack(self, user):
        if not self.isAlive:
            print(f"{self.name} is already DEAD!")
            return

        print(f"{self.name} casts a spell on {user.name}")
        isDead = user.gotAttacked(self.power)
        if isDead:
            print(f"{user.name} is DEAD!")


maulik = Wizard("Maulik", 25)
harshil = Archer("Harshil", 2, 15)

for round_num in range(1, 5):
    print(f"\n--- Round {round_num} ---")
    harshil.attack(maulik)
    print(f"Maulik's health: {maulik.health}")
    maulik.attack(harshil)
    print(f"Harshil's health: {harshil.health}")
