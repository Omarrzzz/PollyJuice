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
        for c in range(image_width):
            row.append(flat_image[r * image_width + c])
        image_in_matrix.append(row)
    return image_in_matrix

def convert_matrix_to_image(matrix: list) -> Image.Image:
    out_array = numpy.array(matrix, dtype=numpy.uint8)
    filtered_image = Image.fromarray(out_array)
    return filtered_image


def save_matrix_to_image(matrix, output_path):
    out_image = convert_matrix_to_image(matrix)

    if os.path.isdir(output_path):
        out_image.save(os.path.join(output_path, "Output_image.png"))
    else:
        out_image.save(output_path)
    return 0

if __name__ == "__main__":
    main()