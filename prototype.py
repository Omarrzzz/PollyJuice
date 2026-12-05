from PIL import Image
import numpy
import os

import filters

file_name = input("File Name: ").strip()
path = input("Distination to save the image: ").strip() or "~/Pictures/"
path = os.path.expanduser(path) ## replaces ~ with the coorespining distination 


def main():
    image = Image.open(file_name).convert("RGB") 
    width = image.width
    height = image.height

    image_in_matrix = convert_image_to_matrix(image, height, width)

    # TODO change this to a filter selection function
    grayed_image_in_matrix = filters.grayscale(image_in_matrix, height, width)

    save_matrix_to_image(grayed_image_in_matrix, path)
    
    image.close()    
    return 0


def convert_image_to_matrix(image_file, image_height, image_width):
    flat_image = image_file.get_flattened_data()
    image_in_matrix = []

    for r in range(image_height):
        row = []
        for c in range(width):
            row.append(flat_image[r * width + c])
        image_in_2d.append(row)
