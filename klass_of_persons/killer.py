import random
class killer:
    def __init__(self,name):# даём имя и хп персонажу
       self.name=name
       self.HP=150
       self.speed=2





    def deal_damage(self):

       self.damage=random.randint(25,45) #выбераем число урона возвращаем его
       critical_damage=1#random.randint(1,100)
       print(critical_damage)
       if critical_damage in range(5):
           self.damage=90
    def take_damage(self,taking_damage):

       self.taking_damage=taking_damage#принимаем урон наносимый противником
       perce_protection=random.randint(1,5)/100#
       dexterity=random.randint(1,100)
       print(dexterity)
       if dexterity <=95:
         taking_damage -= round(taking_damage*perce_protection)# наносим урон с учётом защиты
         print(f"{self.HP} - {taking_damage}")
         self.HP-=taking_damage#
         print(f"{self.HP}")
       else:
          print("miss")