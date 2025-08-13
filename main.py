from PIL import Image
from random import random

image = Image.new("RGB", size=(200,100))

for y in range(100):
    for x in range(100):
        coinflip = random()
        if coinflip >= 0.5:
            new_pixel = (255, 255, 255)
        else:
            new_pixel = (0, 0, 0)
        image.putpixel((x, y), new_pixel)
        print(f"Pixel at ({x},{y}): {image.getpixel((x,y))}")