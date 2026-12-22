# Напишите генератор generate_random_name(), используя модуль random,
# который генерирует два слова из латинских букв от 1 до 15 символов, разделенных пробелами
# Например при исполнении следующего кода:
# gen = generate_random_name()
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
#
# Выводится:
# tahxmckzexgdyt ocapwy
# dxqebbukr jg
# aym jpvezfqexlv
# iuy qnikkgxvxfxtxv

import random
import string


# Здесь пишем код
# def generate_random_name():
#     while True:
#         word = ''.join(random.choices(string.ascii_letters, k=random.randint(1, 15)))
#         word2 = ''.join(random.choices(string.ascii_letters, k=random.randint(1, 15)))
#         yield f'{word} {word2}'
#
# gen = generate_random_name()
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))


def generate_random_name():
    choices = random.choices
    randrange = random.randrange          # будет быстрее при обращении к модулям через локалки
    letters = string.ascii_letters

    while True:
        word1 = ''.join(choices(letters, k=randrange(1, 16)))
        word2 = ''.join(choices(letters, k=randrange(1, 16)))
        yield f'{word1} {word2}'

gen = generate_random_name()
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))