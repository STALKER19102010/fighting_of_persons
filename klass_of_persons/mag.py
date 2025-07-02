import random
from operator import index


class mag:
    def __init__(self,name):# даём имя и хп персонажу
       self.name=name
       self.HP=250
       self.speed=3





    def deal_damage(self):

       self.damage=random.randint(15,30) #выбераем число урона возвращаем его
       critical_damage=1#random.randint(1,100)
       print(critical_damage)
       if critical_damage in range(5):
           self.damage=random.randint(15,25)

    def take_damage(self, taking_damage):

        self.taking_damage = taking_damage  # принимаем урон наносимый противником
        perce_protection = random.randint(5, 15) / 100  #
        dexterity = random.randint(1, 100)
        print(dexterity)
        if dexterity <= 98:
            taking_damage -= round(taking_damage * perce_protection)  # наносим урон с учётом защиты
            print(f"{self.HP} - {taking_damage}")
            self.HP -= taking_damage  #
            print(f"{self.HP}")
        else:
            print("miss")
    def fighting(self,attacking_player,list_of_players):
        player_num=int()
        defending_player=""
        if len(list_of_players)<3:
            attacking_player.speed=2
        for i in range(attacking_player.speed):

            while True:
                if i==0:
                    defending_player = input(
                        f"игрок {attacking_player.name} напишите кому вы хотите нанести урон аттакой")

                elif i==1:
                    defending_player=list_of_players[(player_num+1)%len(list_of_players)].name
                elif i==2:
                    defending_player = list_of_players[(player_num-2)%len(list_of_players)].name
                name_in_list = False
                for player_x in list_of_players:
                    if player_x.name == defending_player:
                        defending_player = player_x
                        attacking_player.deal_damage()
                        print(
                            f"{attacking_player.name} наносит  {defending_player.name}  {attacking_player.damage} урона")
                        if attacking_player.name ==defending_player.name:
                            self.damage=0
                        defending_player.take_damage(self.damage )
                        name_in_list = True
                        player_num = list_of_players.index(player_x)

                if name_in_list == True:
                    break
                print(i)
                print("неправельное имя игрока")

        if defending_player.HP <= 0:
            print(f"игрок {defending_player.name} погиб")
            list_of_players.remove(defending_player)
        if len(list_of_players) <= 1:
            print(f"игрок {list_of_players[0].name} победил")
            exit()