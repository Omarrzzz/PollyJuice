from PIL import Image
import numpy

file_name = input("File Name: ").strip()

image = Image.open(file_name).convert("RGB") 
width = image.width
height = image.height

def convert_image_to_matrix(image_file):
    flat_image = image_file.get_flattened_data()
    image_in_2d = []

    for r in range(height):
        row = []
        for c in range(width):
            row.append(flat_image[r * width + c])
        image_in_2d.append(row)
<<<<<<< HEAD

image.close()
=======
>>>>>>> 002f349024d7da4e8f367a986627e2155601be69
