import random
class tank:
    def __init__(self,name):
       self.name=name
       self.HP=500.0
       self.speed=1




    def deal_damage(self):
       damage=random.randint(10,15)
       return damage
    def take_damage(self,taking_damage):
       self.taking_damage=taking_damage
       perce_protection=random.randint(1,100)
       if perce_protection<=95:
          perce_protection = random.randint(15,30)//100

       else:
          perce_protection = 0,9
       taking_damage -= round(taking_damage*perce_protection)
       self.HP-=taking_damage