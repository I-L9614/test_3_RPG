import random
class Goblin:
    def __init__(self,name,type = 'goblin', armor_rating = 1):
        self.name = name
        self.hp = 20
        self.type = type
        self.speed = random.randint(5, 10)
        self.power = random.randint(5, 10)
        self.armor_rating = armor_rating
        self.weapon = random.choice(['Knife','sword', 'axe'])
    
    def speak(self):
        print(f"I'm the {self.type} {self.name} and i'm going to kill you")
    
    def attack(self):
        att = random.randint(0,20)
        att += self.speed
        return att