from klass_of_persons.tank  import tank
from klass_of_persons.killer   import killer
from klass_of_persons.mag    import mag
from klass_of_persons.healer    import healer
while True:
    try:
        print("ввeдите кол-личества игроков (от 1 до 8 )")
        quantity_players=int(input()) # ввод кол-личества игроков
        if quantity_players <= 1:
            print("нихватка игроков")


        elif quantity_players > 8:
            print("слишком много игроков")
        else:
            break

    except:
        print("введите число")
list_of_klass=[tank,killer,mag,healer]
print("выберете класс")


list_of_name= []#coздание словаря
list_of_players=[]# создание спискa


for i in range(quantity_players):#
    while True:
        try:

            print("введите номер класса")
            numb_of_klass=int((input("")))-1


            if numb_of_klass in range(len(list_of_klass)):
                print("ввидите имя от 1 до 15 символов")
                name=input("")
                if len(name)>15:
                    print("слишком много символов")
                elif len(name)==0:
                    print("слишком мало символов")
                elif name in list_of_name:
                    print("данное имя уже используется")
                else:
                    break
            else:
                print("")
        except:
            print("вы ввели несоответствующий символ")
    print(f"вы выбрали класс {list_of_klass[numb_of_klass ]}")
    list_of_players.append([f"player{i+1}"])
    list_of_players[len(list_of_players)-1]=list_of_klass[numb_of_klass](name)
    list_of_name.append(name)





