# class Fruit:
#     def __init__(self, n='Фрукт', w=0,c='Белый'):
#         self.name = n
#         self.washed = w
#         self.color = c
#     def wash(self):
#         print(f'Фрукт {self.name} помыт')
#
#
#     def about_me(self):
#         print(f'Я фрукт {self.name}, который весит {self.washed}')
#         print(f'А цвет у меня {self.color}')
#
#
# f1 = Fruit('Груша', 250, 'Зелёный')
# f1.about_me()
# f1.wash()
# f2 = Fruit('Яблоко', 210, 'Красный')
# f2.about_me()
# f2.wash()
# f3 = Fruit('Лимон', 310, 'Жёлтый')
# f3.about_me()
# f3.wash()

# class Animal:
#     def __init__(self, n, a, m, t, s):
#         self.name = n
#         self.age = a
#         self.mass = m
#         self.type = t
#         self.sound = s
#
#
#     def info(self):
#         print(f'{self.type} {self.name}, {self.age} года, вес {self.mass} кг.')
#
#
#     def feed(self):
#         print(f'Животное {self.name}, поело')
#
#
#     def make_sound(self):
#         print(f'{self.sound}')
#
# f1 = Animal('Барсик', 3, 4, 'Кот', 'Мяу-мяу')
# f1.info()
# f1.feed()
# f1.make_sound()
# f2 = Animal('Рекс', 5, 15, 'Собака', 'Гав-гав')
# f2.info()
# f2.feed()
# f2.make_sound()
# f3 = Animal('Кеша', 2, 0.5, 'Попугай', 'Чики-рики')
# f3.info()
# f3.feed()
# f3.make_sound()

# class Vegetables:
#     def __init__(self, n='Овощ', m=0, c='Цвет'):
#         self.name = n
#         self.mass = m
#         self.color = c
#
#     def about_me(self):
#         print(f'Овощ {self.name}, имеет вес {self.mass} грамм и цвет {self.color}.')
#
#     def wash(self):
#         print(f'Мы помыли {self.name}!')
#
#
# f1 = Vegetables('Помидор', 350, 'Крассынй')
# f1.about_me()
# f1.wash()
#
# f2 = Vegetables('Морковка', 216, 'Ораньжевый')
# f2.about_me()
# f2.wash()
# f3 = Vegetables('Редиска', 100, 'Фиолетовый')
# f3.about_me()
# f3.wash()
# f4 = Vegetables('Картошка', 325, 'Желтоватый')
# f4.about_me()
# f4.wash()

# class Dota2_players:
#     def __init__(self, n='Звание',r1=0, r2=0, g='Уровень игры'):
#         self.name = n
#         self.rating1 = r1
#         self.rating2 = r2
#         self.game_level = g
#
#     def rank(self):
#         print(f'Игрок имеющий звание {self.name}, имеет рейтинг в диапазоне\n'
#               f'от {self.rating1} до {self.rating2},\n'
#               f'И его уровень игры характеризуется: {self.game_level}')
#
# # Уровень игры
#
# f1 = Dota2_players('Рекрут', 0, 769, 'базовые механики, первые шаги в игре')
# f1.rank()
# print()
# f2 = Dota2_players('Страж', 770, 1539, 'осваивает основы, учится командной работ')
# f2.rank()
# print()
# f3 = Dota2_players('Рыцарь', 1540, 2309, 'улучшает навыки, понимает механики')
# f3.rank()
# print()
# f4 = Dota2_players('Герой', 2310, 3079, 'хорошее знание карты, стратегическое мышление')
# f4.rank()
# print()
# f5 = Dota2_players('Легенда', 3080, 3849, 'глубокое понимание игры')
# f5.rank()
# print()
# f6 = Dota2_players('Властелин', 2850, 4619, 'высокий индивидуальный скилл')
# f6.rank()
# print()
# f7 = Dota2_players('Дивай', 4620, 5619, 'превосходный уровень игры')
# f7.rank()
# print()
# f8 = Dota2_players('Титан', 5620, 'и более', 'вершина мастерства, попадание в топ региона')
# f8.rank()

