import random
class Player:
    def __init__(self, name= "itamar"):
        self.name = name
        self.hp = 50
        self.speed = random.randint(5,10)
        self.power = random.randint(5, 10)
        self.armor_rating = random.randint(5, 15)
        self.profession = random.choice(['fighter','cure'])
        if self.profession == 'cure':
            self.hp += 10
        else:
            self.power += 2

    
    def speak(self):
        print(f"I am {self.name} and i'm going to crush you")
    
    def attack(self, func):
        att = func
        att += self.speed
        return att
