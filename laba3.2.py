text = input("Введите текст: ")

f = open('user_input.txt', 'w')
f.write(text)
f.close()

print("Текст записан в файл!")

d = input("Хотите добавить еще текст? (да/нет): ")

if d.lower() == 'да':
    new_text = input("Введите текст для добавления: ")
    f = open('user_input.txt', 'a')
    f.write("\n" + new_text)
    f.close()
    print("Текст добавлен!")
else:
    print("Программа завершена")