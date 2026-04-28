from PIL import Image, ImageDraw, ImageFont

dictionary = {"новый год":"img/task3/1.jpg",
              "8 марта":"img/task3/2.jpg",
              "день знаний":"img/task3/3.jpg",
              "день рождения":"img/task3/4.jpg"}

result = input("К какому празднику вам нужна открытка(Новый год, 8 марта, День знаний, День рождения):").lower()
name = input("Введи имя того, кого хотите поздравить:")

if not name:
    name = "Друг"

if result in dictionary:
    try:
        image = Image.open(dictionary.get(result))
    except FileNotFoundError as message:
        print("Файл не найден: ", message)
        exit()
else:
    print("Такого праздника нет")
    exit()

draw = ImageDraw.Draw(image)

try:
    font = ImageFont.truetype("img/task3/Montserrat_Bold.ttf", size=30)
except OSError:
    font = ImageFont.load_default()

draw.text((50, 100), f"«{name}, поздравляю!»", fill="Black",font=font)

try:
    image.save("img/task3/new_img.png")
except FileNotFoundError as message:
    print("Файл не найден: ", message)
    exit()

image.show()