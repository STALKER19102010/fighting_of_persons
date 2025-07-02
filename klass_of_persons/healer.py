import random
import random
from operator import index
from random import randint


class healer:
    def __init__(self,name):# даём имя и хп персонажу
       self.name=name
       self.HP=250
       self.speed=1





    def deal_damage(self):

       self.damage=random.randint(10,20) #выбераем число урона возвращаем его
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

    def fighting(self, attacking_player, list_of_players):
        for i in range(attacking_player.speed):
            healing=random.randint(5,40)
            if self.HP + healing > 250:
                healing=250-self.HP
            while True:
                if self.HP<250:
                    print(f"Если вы хотите исцелить {healing} HP( нажмите 1) \nЕсли вы хотите нансти урон (нажмите 2) ")
                    key=input("")
                else:
                    print("макс.НР")
                    key="2"
                if key=="1":
                    print(f"игрок {self.name} востонавливает {healing} HP ")

                    print(f"{self.HP} + {healing}")
                    self.HP += healing
                    print(f"{self.HP}")
                    break

                elif key=="2":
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
    def passive(self,list_of_players):

        healing=random.randint(1,8)
        if self.HP + healing > 250:
            healing = 250 - self.HP
        print(f"игрок {self.name} востонавливает {healing} HP ")
        print(f"{self.HP} + {healing}")
        self.HP += healing
        print(f"{self.HP}")
