from PIL import Image, ImageDraw, ImageFont

dictionary = {"новый год":"img/task3/1.jpg",
              "8 марта":"img/task3/2.jpg",
              "день знаний":"img/task3/3.jpg",
              "день рождения":"img/task3/4.jpg"}

result = input("К какому празднику вам нужна открытка(Новый год, 8 марта, День знаний, День рождения):").lower()
name = input("Введите имя того, кого хотите поздравить:")

if not name:
    name = "Друг"

if result in dictionary:
    try:
        image = Image.open(dictionary[result])
    except FileNotFoundError as message:
        print("Файл не найден: ", message)
        exit()
else:
    print("Такого праздника нет")
    exit()

draw = ImageDraw.Draw(image)

font = input("Выберите шрифт(1 - Montserrat, 2 - Roboto):")

match font:
    case "1": font = "Montserrat.ttf"
    case "2": font = "Roboto.ttf"
    case _: font = "Montserrat.ttf"
try:
    font = ImageFont.truetype("img/task3/"+font, size=30)
except OSError:
    font = ImageFont.load_default()

fill = input("Выберите цвет(1 - Черный, 2 - Белый):")

match fill:
    case "1": fill = (0, 0, 0)
    case "2": fill = (255, 255, 255)
    case _: fill = (0, 0, 0)

position = input("Выберите позицию(1 - Вверху, 2 - Внизу):")

text = f"«{name}, поздравляю!»"

bbox = draw.textbbox((0,0), text, font=font)

text_w = bbox[2] - bbox[0]
text_h = bbox[3] - bbox[1]

match position:
    case "1": position = ((image.width - text_w) // 2, 20)
    case "2": position = ((image.width - text_w) // 2, image.height - text_h - 20)
    case _: position = ((image.width - text_w) // 2, 20)

draw.text(position, text, fill=fill,font=font)

try:
    image.save("img/task3/new_img.png")
except FileNotFoundError as message:
    print("Файл не найден: ", message)
    exit()

image.show()