from PIL import Image

dictionary = {"новый год":"img/task2/1.jpg",
              "8 марта":"img/task2/2.jpg",
              "день знаний":"img/task2/3.jpg",
              "день рождения":"img/task2/4.jpg"}

result = input("К какому празднику вам нужна открытка(Новый год, 8 марта, День знаний, День рождения):").lower()

if result in dictionary:
    try:
        image = Image.open(dictionary.get(result))
    except FileNotFoundError as message:
        print("Файл не найден: ", message)
        exit()
else:
    print("Такого праздника нет")
    exit()

image.show()
