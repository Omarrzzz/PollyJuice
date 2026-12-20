import os

import numpy as np 
from PIL import Image 

def convert_image_to_RGB_matrix(image_path):
    # Filters work on RGB pixel matrices, so normalize the image format here.
    with Image.open(image_path).convert("RGB") as img:
        matrix_image = np.asanyarray(img)
    return matrix_image

def convert_matrix_to_image(matrix) -> Image.Image:
    # Rebuild a PIL image after the filters finish processing the matrix.
    out_array = np.array(matrix, dtype=np.uint8)
    filtered_image = Image.fromarray(out_array)
    return filtered_image

def save_image_to_path(final_image, save_path):
    # If given a folder, use a standard output filename; otherwise use the path directly.
    if os.path.isdir(save_path):
        final_image.save(os.path.join(save_path, "Output_image.png"))
    else:
        final_image.save(save_path)
    return 0
