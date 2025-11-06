import random
class Orc:
    def __init__(self,name, type = 'orc'):
        self.name = name
        self.hp = 50
        self.type = type
        self.speed = random.randint(0,5)
        self.power = random.randint(10,15)
        self.armor_rating =random.randint(2,8)
        self.weapon = random.choice(['Knife','sword', 'axe'])

    def speak(self):
        print(f"I'm the {self.type} {self.name} and i'm mad")
    
    def attack(self):
        att = random.randint(0,20)
        att += self.speed
        return att
