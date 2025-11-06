from core.goblin import *
from core.orc import *
from core.player import *
import random

class Game:

    def roll_dice(sides):
        return random.randint(0, sides)
    
    def show_menu():
        return input("Enter B for battle or X to exit:")

    def create_player():
        name = input("enter player name:")
        player = Player(name)
        return player.name
    
    def choose_random_monster():
        name = input("enter monster name:")
        monsters = [Orc(name),Goblin(name)]
        monster = random.choice(monsters)
        return monster
    
    def battle(player,monster):
        
            for i in player,monster:
                roll = Game.roll_dice(6)
                roll += i.speed
            if player(roll) > monster(roll) or player(roll) == monster(roll):
                attack = player.attack(Game.roll_dice(20))
                if  attack > monster.armor:
                    print("injury")
                    damage = (player.power + roll)
                    monster.hp -= damage
                    if monster.hp <= 0:
                            return f'winner:{player.name}'
            else:
                if monster.weapon == 'knife':
                    damage = damage * 0.5
                elif monster.weapon == 'sword':
                    damage = damage * 1
                elif monster.weapon == 'axe':
                    damage = damage * 1.5
                player.hp -= damage        
                if player.hp <= 0:
                    return f'winner:{monster.name}'
                else:
                    print(f"player: {player.hp}. monster:{monster.hp}")
                    
             
    
    def start():
        chois = Game.show_menu()
        if chois == 'B':
            player = Game.create_player()
            monster = Game.choose_random_monster()
            battel = Game.battle(player,monster)
        
        else:
            return "Bye"

game = Game.start()              
print(game)    


                    
    



            

