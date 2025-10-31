print("Hello world")
from klass_of_persons.tank import tank
from klass_of_persons.killer import killer
from klass_of_persons.mag import mag
from klass_of_persons.healer import healer
import sqlite3

def passs():
    for _ in range(5):
        print("")

con = sqlite3.connect("players")
cur = con.cursor()
cur.execute('''
    CREATE TABLE IF NOT EXISTS users(
        u_name TEXT,
        u_person INTEGER,
        u_password TEXT
    );
''')

while True:
    try:
        print("ввeдите кол-личества игроков (от 2 до 8 )")
        quantity_players = int(input())
        if quantity_players <= 1:
            print("нихватка игроков")
        elif quantity_players > 8:
            print("слишком много игроков")
        else:
            break
    except:
        print("введите число")

list_of_klass = [tank, killer, mag, healer]
list_of_name = []
list_of_players = []

for i in range(quantity_players):
    action_function = True
    register = True
    name = None
    numb_of_klass = None
    password = None

    while action_function:
        print(f"игрок {i+1} выберете действие\n + - добавить и сохранить персонажа\n @ - использовать сохранёного персонажа\n Enter - создать персонажа"
              "рсонажа (после игры персонаж будет утерян)  \n ! - просмотреть cохранёных персонажей ")
        action = input()
        passs()

        if action == "@":
            print("введите  имя")
            name = input("")
            pers_bd = cur.execute(
                "SELECT *  FROM users WHERE u_name = ?",
                (name,)
            ).fetchone()

            if pers_bd is None:
                print("персонаж с таким именем не сохранён ")
            elif name in list_of_name:
                print("такое имя уже существует")
            else:

                print("введите  пароль")
                password = input("")
                if password != pers_bd[2]:
                    print(" неверный пароль")
                else:
                    numb_of_klass = pers_bd[1]
                    name = pers_bd[0]

                    register = False
                    action_function = False

        elif action =="+":
            action_function=False
        elif action == "!":
            cur.execute("SELECT u_name FROM users")
            print(cur.fetchall())

        elif action == "":
            action_function = False
            register = True

        else:
            print("неверое действие")

    while register:
        try:
            print(
                "введите номер класса \n 1 - танк \n увеличеное здоовье, \n усиленая защита, \n шанс на 90% защиту, \n 1 атакa за ход,\n уменьшеный урон\n не может увернуться \n \n"
            )
            print(
                "2 - убийца \n увеличеный урон, \n шанс на очень сильную атаку, \n 2 атаки за ход, \n увеличеный шанс на уворот,\n уменьшеное здоровье\n уменьшение защиты \n \n"
            )
            print(
                "3 - маг \n атак по площаде(до 3 человек), \n поджигание противников до следующей атаки , \n 1 атака в ход,\n уменьшеный урон \n \n"
            )
            print(
                "4 - целитель \n возможность хилиться при атаке самого себя, \n пасивное исцеление каждый раунд,  \n 2 атаки в ход,\n уменьшеная защита \n \n"
            )

            numb_of_klass = int(input("")) - 1

            if numb_of_klass in range(len(list_of_klass)):
                print("ввидите имя от 1 до 15 символов")
                name = input("")

                if len(name) > 15:
                    print("слишком много символов")

                elif len(name) == 0:
                    print("слишком мало символов")

                elif name in list_of_name:
                    print("такое имя уже существует")

                elif  action == "+":
                    cur.execute("SELECT 1 FROM users WHERE u_name = ?", (name,))

                    if cur.fetchone():
                        print("игрок с таким именем уже зарегестрирован")

                    else:
                        print("введите пароль")
                        password = input()

                        cur.execute("SELECT 1 FROM users WHERE u_password = ?", (password,))
                        result = cur.fetchone()
                        cur.execute(
                            "INSERT INTO users (u_name, u_person, u_password) VALUES (?, ?, ?)",
                            (name, numb_of_klass, password)
                        )
                        con.commit()
                        break


                else:
                    break

            else:
                print("")
        except ValueError:
            print("вы ввели несоответствующий символ")






    list_of_players.append([f"player{i+1}"])
    list_of_players[len(list_of_players) - 1] = list_of_klass[numb_of_klass](name)
    list_of_name.append(name)

    print("игроки")
    for i in list_of_players:
        print(i.name, i.clas )
    passs()
con.close()



