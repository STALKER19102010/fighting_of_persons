import random
class tank:
    def __init__(self,name):# даём имя и хп персонажу
       self.name=name
       self.HP=500.0
       self.speed=1




    def deal_damage(self):

       self.damage=random.randint(7,13) #выбераем число урона возвращаем его

    def take_damage(self,taking_damage):

       self.taking_damage=taking_damage#принимаем урон наносимый противником
       perce_protection=random.randint(1,100)#

       if perce_protection<=95:# оприделяем защиту обычная или критическая

          perce_protection = random.randint(20,30)/100#   }
          print(perce_protection )
       else:#                                                    }=> оприделяем % защиты

          perce_protection = 0,9#                                }



       taking_damage -= taking_damage*perce_protection# наносим урон с учётом защиты
       taking_damage=round(taking_damage )
       print(f"{self.HP} - {taking_damage}")
       self.HP-=taking_damage#
       print(f"{self.HP}")