# Задание 3
"""
Итератор, обрабатывающий списки с любым уровнем вложенности
"""
class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.list = [(self.list_of_list, 0)]

    def  __iter__(self):
        return self

    def __next__(self):
        while self.list:
            current_list, index = self.list[-1]

            if index >= len(current_list):
                self.list.pop()
                continue

            item = current_list[index]

            self.list[-1] = (current_list, index + 1)

            if isinstance(item, list):
                self.list = self.list + [(item, 0)]
                continue

            return item

        raise StopIteration


def test_3():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


if __name__ == '__main__':
    test_3()