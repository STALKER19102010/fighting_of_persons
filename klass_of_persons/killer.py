import random

class killer:
    def __init__(self,name):# даём имя и хп персонажу
       self.name=name
       self.HP=150
       self.speed=2

       self.dexterity = 10
       self.protect = [3, 18]
       self.damage = [25, 45]
       self.clas = "убивца"


    def passive_attacking_effect(self,list_of_players,defending_player,speed,fight):
       self.defending_player=defending_player
       self.fight=fight
       self.fight  = True

       return(defending_player)
        #выбераем число урона возвращаем его
       critical_damage=random.randint(1,5)
       if critical_damage <=5:
           self.damage=[90, 90]
       else: self.damage = [25, 45]


