from PIL import Image
import numpy

file_name = input("File Name: ").strip()

image = Image.open(file_name).convert("RGB") 
width = image.width
height = image.height

def convert_image_to_matrix(image_file:Image)->list:
    flat_image = image_file.get_flattened_data()
    image_in_2d = []

    for r in range(height):
        row = []
        for c in range(width):
            row.append(flat_image[r * width + c])
        image_in_2d.append(row)
    return image_in_2d

matrix = convert_image_to_matrix(image)






def convert_matrix_to_image(matrix:list)->Image.Image:
    out_array = numpy.array(matrix, dtype=numpy.uint8)
    filtered_image = Image.fromarray(out_array)
    return filtered_image