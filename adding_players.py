from klass_of_persons.tank  import tank
quantity_players=2 # ввод кол-личества игроков
name_of_players= {}
list_of_players=[]
for i in range(quantity_players):
    name_of_players[f"player{i+1}"]=input("") # здание словаря с иминами пользователей
for numbers,name  in name_of_players.items() :
    numbers=tank(name)
    list_of_players.append (numbers)
for i in list_of_players :
    print(i.name)
# for i in name_of_players:
#     print(i)
# for i in range(quantity_players):
#     list_of_players+=([f"player{i}"])
# for i in list_of_players:
#     print(i)