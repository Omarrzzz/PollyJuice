import numpy as np 
import os 
from PIL import Image 

def get_image_path_from_terminal():
    # Ask for the file that will be processed.
    image_path = input("Image path: ").strip()

    return image_path

def get_image_save_path():
    # Use the Pictures folder when no output path is provided.
    path = input("Distination to save the image: ").strip() or "~/Pictures/"
    path = os.path.expanduser(path) ## replaces ~ with the coorespining distination

    return path 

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

def get_effect_factor(effect_name, range:tuple)->float:
    # Ask for the multiplier usefilters_countd by effects such as brightness.
    while True:
        try:
            factor = float(input(f"Input the factore from {range[0]} to {range[-1]} for the effect {effect_name}: "))

            if factor <= range[-1] and factor >= range[0]:
                break
        except:
            try:
                factor = float(input(f"Ivalid factor, try again from {range[0]} to {range[-1]}: "))

                if factor <= range[-1] and factor >= range[0]:
                    break
            except:
                continue
            break
    
    return factor

def choose_filter(filters_list:list)->int:
    # Show the menu and return the chosen filter's zero-based index.
    filters_count = len(filters_list)
    print("Choose a filter:")

    for i, filter_name in enumerate(filters_list, start=1):
        print(f"{i}. {filter_name}")

    while True:
        try:
            choice = int(input(f"Your choice {1}-{filters_count}: ").strip())
            
            if choice <= filters_count and choice > 0:
                break
            else:
                print("Choice out of range! try again.")
        except:
            print("Invalid choice! try again.")

    return (choice - 1)
