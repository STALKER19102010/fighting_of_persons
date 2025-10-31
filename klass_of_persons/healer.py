
import random

def passs():
    for _ in range(5):
        print("")


class healer:
    def __init__(self,name):# даём имя и хп персонажу

       self.name=name
       self.HP=250
       self.speed=2
       self.damage = [15, 25]
       self.dexterity = 5
       self.protect = [5, 20]
       self.clas = "целитель"









    def heal(self,defending_player,fight):
        self.defending_player = defending_player
        self.fight = fight


        healing = random.randint(5, 40)
        if self.HP + healing > 250:
            healing = 250 - self.HP


        if self.HP<250:
            print(f"игрок {self.name} востонавливает {healing} HP ")
            print(f"{self.HP} + {healing}")
            self.HP += healing
            print(f"{self.HP}")
            return True
        else:
            print("макс.НР")
            return False






        if len(list_of_players) <= 1:
            print(f"игрок {list_of_players[0].name} победил")
            exit()
    def passive(self,list_of_players):

        healing=random.randint(1,8)
        if self.HP + healing > 250:
            healing = 250 - self.HP
        else:
            print(f"игрок {self.name} востонавливает {healing} HP ")
            print(f"{self.name}: {self.HP} + {healing}")
            self.HP += healing

