f = open('example.txt', 'w')
f.write("Первая строка\n")
f.write("Вторая строка\n")
f.write("Третья строка\n")
f.write("Четвертая строка\n")
f.close()

print("Файл создан!")


def read_file(x):
    try:
        f = open('example.txt', 'r')

        if x == 1:
            a = f.read()
            print("Весь файл:")
            print(a)

        elif x == 2:
            print("Построчно:")
            n = 1
            for line in f:
                print(f"Строка {n}: {line}", end='')
                n += 1

        else:
            print("Неправильный выбор! Используй 1 или 2")

        f.close()

    except:
        print("Ошибка! Файл не найден")


print("\n1 - чтение всего файла")
print("2 - построчное чтение")

v = int(input("Выбери способ чтения (1 или 2): "))

read_file(v)