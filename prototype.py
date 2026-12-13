import filters
import math
import numpy
import os

from PIL import Image
from simple_image_handler import *

# The menu order matches the cases in the filter-selection loop below.
FILTER_LIST = ["Grayscale", "Brightness", "Posterize", "Contrast", "Saturation", "Pixelate", "Blur"]
BRIGHTNESS_FACTOR_RANGE = (0, 2)
POSTERIZE_LEVEL_RANGE = (2, 16)
CONTRAST_FACTOR_RANGE = (0, 3)
SATURATION_FACTOR_RANGE = (0, 3)
PIXELATION_FACTOR_RANGE = (2, 50)
BLUR_FACTOR_RANGE = (1, 10)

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