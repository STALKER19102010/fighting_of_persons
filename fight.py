
from adding_players import  list_of_players
import random

deff_players={}
attacking_player_damage=()
def passs():
    for _ in range(40):
        print("")

def print_():

    passs()

    for player in list_of_players:

        if player.HP <= 0:
            print(f"игрок {player.name} погиб\n")
            list_of_players.remove(player)
        if len(list_of_players) <= 1:
            print(f"игрок {list_of_players[0].name} победил\n")
            exit()
        if player.name in deff_players  :
            if deff_players[player.name]>0:
                print(f"{player.name}: {player.HP} + {deff_players[player.name]}")

            elif deff_players[player.name]<0:
                print(f"{player.name}: {player.HP}  {deff_players[player.name]}")
            else:
                print(f"{player.name}: {player.HP} ")

        else:
            print(f"{player.name}: {player.HP} ")

while True:

    for attacking_player in list_of_players:
        fight = True
        for i in range(attacking_player.speed):


            while fight:
                defending_player = input(
                        f"игрок {attacking_player.name} напишите кому вы хотите нанести урон {i + 1}-ой аттакой\n")
                if defending_player in  [player.name for player in list_of_players]:
                    for player in list_of_players:
                        if player.name==defending_player:

                            if player.name==attacking_player.name and attacking_player.clas!="целитель":
                                print("вы не можете нанести урон самому себе\n")




                            else:
                                defending_player=player
                                fight=False


                else:
                    print("неправельное имя игрока\n")
            fight = True
            if hasattr(attacking_player, 'passive_attacking_effect'):
                attacking_player.passive_attacking_effect(list_of_players, defending_player, i, fight)
                fight = attacking_player.fight
                defending_player = attacking_player.defending_player




            if defending_player.dexterity >=random.randint(1,100):
                print("miss")
                input(" нажмите 'Enter' чтобы продолжить")
                fight  = False
                break
            elif defending_player==attacking_player:
                if attacking_player.clas == "целитель":
                    if attacking_player.heal(defending_player, fight) == True:
                        if defending_player.name not in deff_players:
                            deff_players[defending_player.name] = attacking_player.healing
                        elif defending_player.name in deff_players:
                            deff_players[defending_player.name] += attacking_player.healing
                        continue

                pass
            else:
                if hasattr(defending_player, 'passive_taking_damage_effect'):
                    defending_player.passive_taking_damage_effect(list_of_players, )

                attacking_player_damage = round(
                    random.choice(attacking_player.damage) * (1 - random.choice(defending_player.protect) / 100))

                defending_player.HP -= attacking_player_damage

                if defending_player.name not in deff_players:
                    deff_players [defending_player.name]=-attacking_player_damage
                elif defending_player.name in deff_players:
                    deff_players[defending_player.name]-=attacking_player_damage

        input(" нажмите 'Enter' чтобы продолжить")
        print_()
        print(f"\n"*4)
        deff_players = {}

        for psassive_of_player in list_of_players:
            if hasattr(psassive_of_player, 'passive'):
                psassive_of_player.passive(list_of_players)

        pass
        input(" нажмите 'Enter' чтобы продолжить")
        print_()






