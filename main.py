'''

''''''
Игра угадай число
Вариант 1 без ф-ции
Вариант 2 с функициями
Компьютер загадывает число от 0-10 . Пользователь вводит значение
число и компьютер выдает 1) угадал ли пользователь число
2)число больше загаданного число меньше загаданного
в конце игры пользователю так же выводится кол-во
попыток
'''

import random
import os
#from playsound import playsound


#функция1 Описание игры
def sayHello():
    # Описание игры (в начале)
    print("\t\t\t\t\t\t\t\tИгра Угадай число")
    print(" H    H  E     E   L       L    O    O")
    print(" H    H  E     E   L       L    O    O")
    print(" HHHHHH  E     E   L       L    O    O")
    print(" H    H  E     E   L       L    O    O")
    print(" H    H  EEEEEEE   L       L    O    O")
    print(" H    H  E     E   L       L    O    O")
    print(" H    H  E     E   LLLLL   L    O    O")

    print("Компьютер загадал число от 0 до 10, попробуешь угадать?")
def logicGame():
    # логика игры (в середине)
    random_number = random.randint(0, 10)  # число загаданное компьютером
    filename = os.path.dirname(__file__) + "\\pik.mp3"
    #playsound(filename)
    user_number = int(input("Введите число: "))
    count = 0  # кол-во попыток
    while user_number != random_number:
        count += 1  # увеличиваем кол-во попыток на 1
        if user_number > random_number:
            print("Неверно. Загаданное число меньше")
        elif user_number < random_number:
            print("Неверно. Загаданное число больше")
        user_number = int(input("Введите число: "))
    r_list = [] #пустой список
    r_list.append(user_number)
    r_list.append(count)
    return r_list


def victory(user_number,count):
    # Победа (конец игры)
    print(f"Верно. Победил число угадано {user_number}")
    print("(^_^)")
    print(f"Число угадано за {count} попыток")
    print("Хотите сыграть ещё да/нет?")
    choice = str(input())
    play_again(choice)

def play_again(choice):
    #return choice
    if choice=="да":
        sayHello()
        r_list = logicGame()
        victory(r_list[0], r_list[1])

sayHello()
r_list = logicGame()
victory(r_list[0],r_list[1])

#(совсем конец игры)
print("Игра закончена")
