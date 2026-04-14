pocket_number = int(input("Введите номер кармана (0-36): "))

if 0 <= pocket_number <= 36:
    if pocket_number == 0:
        print("зелёный")
    elif 1 <= pocket_number <= 10:
        if pocket_number % 2 == 0:
            print("чёрный")
        else:
            print("красный")
    elif 11 <= pocket_number <= 18:
        if pocket_number % 2 == 0:
            print("красный")
        else:
            print("чёрный")
    elif 19 <= pocket_number <= 28:
        if pocket_number % 2 == 0:
            print("чёрный")
        else:
            print("красный")
    elif 29 <= pocket_number <= 36:
        if pocket_number % 2 == 0:
            print("красный")
        else:
            print("чёрный")
else:
    print("ошибка ввода")