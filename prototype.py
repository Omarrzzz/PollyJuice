from PIL import Image
import numpy

file_name = input("File Name: ").strip()

image = Image.open(file_name).convert("RGB") 

width = image.width
height = image.height
flat_image = image.get_flattened_data()
image_in_2d = []

for r in range(height):
    row = []

    for c in range(width):
        row.append(flat_image[r * width + c])

    image_in_2d.append(row)

print(image_in_2d)