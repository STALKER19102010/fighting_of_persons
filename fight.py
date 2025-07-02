from adding_players import  list_of_players
while True:

    for attacking_player in list_of_players:
        attacking_player.fighting(attacking_player,list_of_players)
        for psassive_of_player in list_of_players:
            if hasattr(psassive_of_player, 'passive'):
                psassive_of_player.passive(list_of_players)





