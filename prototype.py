from PIL import Image
import numpy

import filters

file_name = input("File Name: ").strip()
path = "~/Pictures/"
path = input("Distination to save the image[~/Pictures/]: ").strip()

image = Image.open(file_name).convert("RGB") 
width = image.width
height = image.height

def main():
    image_in_matrix = convert_image_to_matrix(image)
    grayed_image_in_matrix = filters.grayscale(image_in_matrix, width, height)
    save_matrix_to_image(grayed_image_in_matrix, path)


def convert_image_to_matrix(image_file):
    flat_image = image_file.get_flattened_data()
    image_in_matrix = []

    for r in range(height):
        row = []
        for c in range(width):
            row.append(flat_image[r * width + c])
        image_in_matrix.append(row)
    return image_in_matrix

def save_matrix_to_image(matrix, output_path):
    image_height = len(matrix)
    image_width = len(matrix[0])

    flatend_pixels = [pixel for row in matrix for pixel in row]

    out_image = Image.new("RGB", (image_width, image_height))
    out_image.putdata(flatend_pixels)
    out_image.save(output_path)
    return 0

image.close()

if __name__ == "__main__":
    main()