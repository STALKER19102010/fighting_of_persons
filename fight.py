from adding_players import  list_of_players
while True:

    for attacking_player in list_of_players:
        for i in range(attacking_player.speed):
            while True:
                defending_player=input(f"игрок {attacking_player.name} напишите кому вы хотите нанести урон {i+1}-ой аттакой")
                name_in_list=False
                for player_x in list_of_players:
                    if player_x.name == defending_player:
                        defending_player = player_x
                        attacking_player.deal_damage()
                        print(f"{attacking_player.name} наносит  {defending_player.name}  {attacking_player.damage} урона")

                        defending_player.take_damage(attacking_player.damage)
                        name_in_list = True
                if name_in_list==True:
                    break
                print("неправельное имя игрока")




        if defending_player.HP<=0:
            print(f"игрок {defending_player.name} погиб")
            list_of_players.remove(defending_player)
        if len(list_of_players) <= 1:
            print(f"игрок {list_of_players[0].name} победил")
            exit()







