from PIL import Image

img = Image.open("1.jpg")

crop = img.crop((100, 100, 400, 400))

crop.save("crop.jpg")