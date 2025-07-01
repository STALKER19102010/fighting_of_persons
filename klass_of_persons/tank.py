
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
    def fighting(self,attacking_player,list_of_players):
        for i in range(attacking_player.speed):
            while True:
                defending_player = input(
                    f"игрок {attacking_player.name} напишите кому вы хотите нанести урон {i + 1}-ой аттакой")
                name_in_list = False
                for player_x in list_of_players:
                    if player_x.name == defending_player:
                        defending_player = player_x
                        attacking_player.deal_damage()
                        print(
                            f"{attacking_player.name} наносит  {defending_player.name}  {attacking_player.damage} урона")

                        defending_player.take_damage(attacking_player.damage)
                        name_in_list = True
                if name_in_list == True:
                    break
                print("неправельное имя игрока")

        if defending_player.HP <= 0:
            print(f"игрок {defending_player.name} погиб")
            list_of_players.remove(defending_player)
        if len(list_of_players) <= 1:
            print(f"игрок {list_of_players[0].name} победил")
            exit()