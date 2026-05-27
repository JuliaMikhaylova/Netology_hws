# Задание 3
"""
Декоратор к заданию 2 по теме "Итераторы.Генераторы"
(генератор, который принимает список списков и возвращает их плоское представление)
"""
import types
import os
from datetime import datetime
from functools import wraps

def logger(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            start_date = datetime.now().strftime("%d.%m.%Y %H:%M") # Дата и время вызова функции

            result = old_function(*args, **kwargs)

            with open(path, "a", encoding="utf-8") as f:
                f.write(f"{start_date} Функция {old_function.__name__} с аргументами {args} {kwargs}\n")

            return result

        return new_function

    return __logger

def flat_generator(list_of_lists):
    for el in list_of_lists:
        i = 0
        while i < len(el):
            yield el[i]
            i += 1

@logger('log.log')
def test_2():

    path = 'log.log'
    if os.path.exists(path):
        os.remove(path)

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)


if __name__ == '__main__':
    test_2()