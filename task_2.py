import types


def flat_generator(list_of_lists):

    for inner_list in list_of_lists:      
        for item in inner_list:          
            yield item                    


def test_2():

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
    print(" Тест test_2() пройден успешно!\n")

    
    print(" Наглядная проверка flat_generator:")
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    print("Исходный список:", list_of_lists_1)
    print("Результат итератора:", list(flat_generator(list_of_lists_1)))

    print("\n Поэлементный вывод через for:")
    for item in flat_generator(list_of_lists_1):
        print(f"  → {item} (тип: {type(item).__name__})")