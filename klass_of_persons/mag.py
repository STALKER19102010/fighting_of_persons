import random
from operator import index


class mag:
    def __init__(self,name):# даём имя и хп персонажу
       self.name=name
       self.HP=250
       self.speed = 3
       self.damage = [5,15]
       self.dexterity = 5
       self.protect = [20, 30]
       self.clas="маг"
       self.burning_persons=[]
    def passive_attacking_effect(self,list_of_players,defending_player,numb_att,fight ):

        self.fight = fight
        self.fight = False
        self.defending_player = defending_player
        self.numb_att=numb_att
        defending_player=defending_player

        if numb_att==0:
            self.burning_persons = []
            self.burning_persons.append(defending_player)
        if defending_player not in self.burning_persons and defending_player.name != self.name:
            self.burning_persons.append(defending_player)


        if numb_att==1:
            self.defending_player=list_of_players[(list_of_players.index(defending_player)+1)%len(list_of_players)]

        elif numb_att==2 and len(list_of_players)>2 :
            self.defending_player = list_of_players[(list_of_players.index(defending_player) - 2) ]




    def passive(self,list_of_players):
        for player in self.burning_persons:
            player.HP-=5
            print(f"игрок {player.name} згорается, - 5 HP ")
            if player.HP <= 0:
                print(f"игрок {player.name} погиб")
                list_of_players.remove(player)
            if len(list_of_players) <= 1:
                print(f"игрок {list_of_players[0].name} победил")
                exit()
            if player.name == player.name:
                print(f"{player.name}: {player.HP} - 5")


