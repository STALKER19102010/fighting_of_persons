
import random
class tank:
    def __init__(self,name):# даём имя и хп персонажу
       self.name=name
       self.HP=500
       self.speed=1
       self.damage=[7,13]
       self.dexterity = 0
       self.clas = "танк"






    def passive_taking_damage_effect(self,taking_damage):


       perce_protection=random.randint(1,100)#

       if perce_protection<=95:# оприделяем защиту обычная или критическая

          perce_protection = random.randint(20,30)/100#   }
          self.protect = [20,30]
       else:#                                                    }=> оприделяем % защиты

          self.protect = [90,90]#                                }






