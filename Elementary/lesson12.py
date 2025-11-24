# gt = ('kuttubek','beyshekeev')
# f = list(gt)
# f.append('16')
# fr = tuple(f)
# print(fr)
#
#
# hg = {
#     'jithg': 'kjng',
#     'kgtnb': 'jgrnbo',
# }
# print(hg.values())
# print(hg.keys())
from os import pwrite

from babel.dates import parse_time

#
# day = input("Введите день недели: ").lower()
#
# if day in GTR:
#     print(f"Температура в {day}: {GTR[day]}°C")
# else:
#     print("Такого дня нет в словаре. Попробуйте снова.")

#     {
#         'кыргызыстан': 'насиление-8 млн человек, очень прекрасное природа'
#     },
#     {
#         'казахстан': 'насиление-19 млн человек, тоже очень хорошая природа и дружулюбные люди'
#     },
#     {
#         'армения': 'насиление-3 млн человек, тоже приятное люди и природа'
#     }
# }





























# movie = {'название': 'начало',
#          'год выпуска': 2010,
#          'режиссер': 'Кристофер Нолан',
#          'главные актеры': ['Леанардо Дикаприо''джозеф гордон-левит','эллен пейдж']
#          }
# print("информфция о любимом фильме:")
# for key, value in movie.items():
#     print(f"{key}: {value}")






# dictionary = {
#     "cat": "кот",
#     "dog": "собака",
#     "apple": "яблоко",
#     "sun": "солнце",
#     "book": "книга"
# }
#
# word = input("Введите английское слово: ").lower()
#
# if word in dictionary:
#     print(f"Перевод слова '{word}' {dictionary[word]}")
# else:
#     print("Такого слова нет в словаре.")






# cities = {
#     "Кыргызстан": {
#         "город": "Бишкек",
#         "население": 1000000,
#         "достопримечательности": ["Площадь Ала-Тоо", "Панфилов парк", "Исторический музей"]
#     },
#     "США": {
#         "город": "Нью-Йорк",
#         "население": 8400000,
#         "достопримечательности": ["Статуя Свободы", "Центральный парк", "Таймс-сквер"]
#     },
#     "Франция": {
#         "город": "Париж",
#         "население": 2140000,
#         "достопримечательности": ["Эйфелева башня", "Лувр", "Нотр-Дам"]
#     }
# }
#
# country = input("Введите название страны: ")
#
# if country in cities:
#
#     info = cities[country]
#
#     print(f"\nИнформация о стране {country}:")
#     print(f"Город: {info['город']}")
#     print(f"Население: {info['население']}")
#     print("Достопримечательности:")
#     for place in info["достопримечательности"]:
#         print(f" - {place}")
# else:
#     print("Информация о такой стране отсутствует.")






# GTR = {
#     "понедельник": 15,
#     "вторник": 17,
#     "среда": 14,
#     "четверг": 18,
#     "пятница": 20,
#     "суббота": 22,
#     "воскресенье": 19
# }
#
# day = input("Введите день недели: ").lower()
#
# if day in GTR:
#     print(f"Температура в {day}: {GTR[day]}°C")
# else:
#     print("Такого дня нет в словаре. Попробуйте снова.")


# ty = {
#     'bukv': 4,
#     'bankai': 6,
#     'terarizm':8,
# }
#
# ht = input('введите слово: ')
# if ht in ty :
#     print('в слове',ht, 'букв:', ty[ht])
# else:
#     print('такого слово нетуу')


# GLASNYE = set('аеёиоуыэюя')
# SOGLASNYE = set('бвгджзйклмнпрстфхцчшщ')
# IGNORE = set('ъь')
#
#
# def count_letters(word: str) -> dict:
#
#     word_lower = word.lower()
#
#     count_glasnye = 0
#     count_soglasnye = 0
#
#     for char in word_lower:
#         if char in GLASNYE:
#             count_glasnye += 1
#         elif char in SOGLASNYE:
#             count_soglasnye += 1
#
#
#     return {
#         'гласные': count_glasnye,
#         'согласные': count_soglasnye
#     }
#
#
#
# words_to_analyze = ["программа", "убунту", "питон", "алгоритм"]
# letter_counts_dict = {}
#
# for word in words_to_analyze:
#     letter_counts_dict[word] = count_letters(word)
#
# print("--- Часть 1: Словарь с подсчетом букв ---")
#
# for word, counts in letter_counts_dict.items():
#     print(f"Слово '{word}': {counts['гласные']} гласных, {counts['согласные']} согласных")
#
#
#
# def main_program():
#     print("\n--- Часть 2: Программа для ввода пользователя ---")
#     while True:
#
#         user_input = input("Введите слово (или 'выход' для завершения): ").strip()
#
#         if user_input.lower() == 'выход':
#             print("Программа завершена.")
#             break
#
#         if not user_input:
#             print("Пожалуйста, введите слово.")
#             continue
#
#
#         result = count_letters(user_input)
#
#
#         print(f"Анализ слова '{user_input}':")
#         print(f"  Количество гласных: {result['гласные']}")
#         print(f"  Количество согласных: {result['согласные']}")
#
#
#         total_letters = result['гласные'] + result['согласные']
#         print(f"  Всего букв (гласные + согласные): {total_letters}")
#
#
#
# if __name__ == "__main__":
#     main_program()



