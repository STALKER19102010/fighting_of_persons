import random

class killer:
    def __init__(self,name):# даём имя и хп персонажу
       self.name=name
       self.HP=150
       self.speed=2





    def deal_damage(self):

       self.damage=random.randint(25,45) #выбераем число урона возвращаем его
       critical_damage=random.randint(1,100)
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
    def fighting(self,attacking_player,list_of_players):
        for i in range(attacking_player.speed):
            while True:
                defending_player = input(f"игрок {attacking_player.name} напишите кому вы хотите нанести урон {i + 1}-ой аттакой")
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


