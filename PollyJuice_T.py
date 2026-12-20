import os

import numpy as np

import filters
from filter_config import (
    BRIGHTNESS_FACTOR_RANGE,
    BLUR_FACTOR_RANGE,
    CONTRAST_FACTOR_RANGE,
    EDGE_DETECT_FACTOR_RANGE,
    FILTER_LIST,
    PIXELATION_FACTOR_RANGE,
    POSTERIZE_LEVEL_RANGE,
    SATURATION_FACTOR_RANGE,
    SHARPNESS_FACTOR_RANGE,
    THRESHOLD_FACTOR_RANGE,
    VIGNETTE_FACTOR_RANGE,
)
from simple_image_handler import (
    convert_image_to_RGB_matrix,
    convert_matrix_to_image,
    save_image_to_path,
)


def get_image_path_from_terminal():
    # Ask for the file that will be processed.
    image_path = input("Image path: ").strip()
    return image_path

def get_image_save_path():
    # Use the Pictures folder when no output path is provided.
    path = input("Distination to save the image: ").strip() or "~/Pictures/"
    path = os.path.expanduser(path) ## replaces ~ with the coorespining distination

    return path 

def get_effect_factor(effect_name, range:tuple)-> float:
    # Ask for the multiplier used by effects such as brightness.
    try:
        factor = float(input(f"Input the factore from {range[0]} to {range[-1]} for the effect {effect_name}: "))
    except TypeError:
        while True:
            try:
                factor = float(input("Ivalid factor, try again from -100 to 100: "))
                if factor <= 100 and factor >= -100:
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
        except:
            continue
        break

    return (choice - 1)


def main():
    print_header()
    still_adding_a_filter = True

    # Load the source image as an RGB matrix for pixel-by-pixel processing.
    image_path = get_image_path_from_terminal()
    image = convert_image_to_RGB_matrix(image_path)
    buffered_image = np.copy(image)

    height, width = len(image), len(image[0])


    # Apply each selected filter to the result of the previous one.
    while still_adding_a_filter:
        buffered_image = select_filter(buffered_image, height, width)

        still_adding_a_filter = input("Do you wish to add another filter[yes/no]: ").lower() == "yes"

    # Convert the final matrix back to an image and save it.
    filtered_image = convert_matrix_to_image(buffered_image)
    save_path = get_image_save_path()

    save_image_to_path(filtered_image, save_path)
    
    return 0

def select_filter(buffered_image, height, width):
    filter_index = choose_filter(FILTER_LIST)
    # Save the elements index from the list first so you can use the name of the filter instead
    selected_filter = FILTER_LIST[filter_index]

    match selected_filter:
        case "Grayscale":
            buffered_image = filters.grayscale(buffered_image, height, width)
        case "Brightness":
            factor = get_effect_factor(FILTER_LIST[filter_index], BRIGHTNESS_FACTOR_RANGE)
            buffered_image = filters.brightness(buffered_image, factor)
        case "Posterize":
            factor = get_effect_factor(FILTER_LIST[filter_index], POSTERIZE_LEVEL_RANGE)
            buffered_image = filters.posterize(buffered_image, factor)
        case "Contrast":
            factor = get_effect_factor(FILTER_LIST[filter_index], CONTRAST_FACTOR_RANGE)
            buffered_image = filters.contrast(buffered_image, factor)
        case "Saturation":
            factor = get_effect_factor(FILTER_LIST[filter_index], SATURATION_FACTOR_RANGE)
            buffered_image = filters.saturation(buffered_image, factor)
        case "Pixelate":
            factor = get_effect_factor(FILTER_LIST[filter_index], PIXELATION_FACTOR_RANGE)
            buffered_image = filters.pixelate(buffered_image, factor)
        case "Blur":
            factor = get_effect_factor(FILTER_LIST[filter_index], BLUR_FACTOR_RANGE)
            buffered_image = filters.blur(buffered_image, factor)
        case "Sharpness":
            factor = get_effect_factor(FILTER_LIST[filter_index], SHARPNESS_FACTOR_RANGE)
            buffered_image = filters.sharpness(buffered_image, factor)
        case "Sepia":
            buffered_image = filters.sepia(buffered_image, height, width)
        case "Threshold":
            factor = get_effect_factor(FILTER_LIST[filter_index], THRESHOLD_FACTOR_RANGE)
            buffered_image = filters.threshold(buffered_image, round(factor))
        case "Edge_detect":
            factor = get_effect_factor(FILTER_LIST[filter_index], EDGE_DETECT_FACTOR_RANGE)
            buffered_image = filters.edge_detect(buffered_image, factor)
        case "Vignette":
            factor = get_effect_factor(FILTER_LIST[filter_index], VIGNETTE_FACTOR_RANGE)
            buffered_image = filters.vignette(buffered_image, factor)

    return buffered_image

def print_header():
    cyan = "\033[96m"
    reset = "\033[0m"
    banner = r"""
 ____    ___   _      _     __   __        _   _   _   ___    ____  _____
|  _ \  / _ \ | |    | |    \ \ / /       | | | | | | |_ _|  / ___|| ____|
| |_) || | | || |    | |     \ V /     _  | | | | | |  | |  | |  |  _|
|  __/ | |_| || |___ | |___   | |     | |_| | | |_| |  | |  | |___ | |___
|_|     \___/ |_____||_____|  |_|      \___/   \___/  |___|  \____||_____|
    """
    print(f"{cyan}{banner}{reset}")

if __name__ == "__main__":
    main()
