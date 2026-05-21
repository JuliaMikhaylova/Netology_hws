# Задание 1
"""
Итератор, который принимает список списков и возвращает их плоское представление,
т.е. последовательность, состоящую из вложенных элементов.
"""
class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.index_out = 0  # индекс текущего списка
        self.index_in = 0   # индекс элемента во вложенном списке

    def __iter__(self):
        return self

    def __next__(self):
        # Проверяем текущий список
        while self.index_out < len(self.list_of_list):
            list = self.list_of_list[self.index_out]

            # Проверяем список во вложенном списке
            if self.index_in < len(list):
                item = list[self.index_in]
                self.index_in += 1
                return item

            # Переходим к следующему
            self.index_out += 1
            self.index_in = 0

        raise StopIteration


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()