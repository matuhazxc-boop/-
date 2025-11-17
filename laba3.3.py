try:
    f = open('example.txt', 'r')

    print("1 - чтение всего файла")
    print("2 - построчное чтение")
    v = int(input("Выбери способ чтения (1 или 2): "))

    if v == 1:
        a = f.read()
        print("Весь файл:")
        print(a)
    elif v == 2:
        print("Построчно:")
        n = 1
        for line in f:
            print(f"Строка {n}: {line}", end='')
            n += 1
    else:
        print("Неправильный выбор!")

    f.close()

except FileNotFoundError:
    print("Файл example.txt не найден! Сначала создайте его.")