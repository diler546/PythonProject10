from PIL import Image

try:
    image = Image.open("img/task1/GiftCard.jpg")
except FileNotFoundError as message:
    print("Файл не найден: ", message)
    exit()

cropped = image.crop((100,300,600,600))
try:
    cropped.save("img/task1/GiftCard2.jpg")
except FileNotFoundError as message:
    print("Файл не найден: ", message)
    exit()

cropped.show()