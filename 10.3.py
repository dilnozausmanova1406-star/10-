from PIL import Image, ImageDraw

name = input("Имя: ")

img = Image.open("1.jpg")

draw = ImageDraw.Draw(img)

draw.text((100, 100), f"{name}, поздравляю!", fill="red")

img.save("new_card.png")