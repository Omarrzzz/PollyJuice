import filters
import math
import numpy
import os

from PIL import Image
from simple_image_handler import *

# The menu order matches the cases in the filter-selection loop below.
# Each entry: (min_val, max_val, default_val, is_int, num_steps) or None if no factor is needed.
FILTER_CONFIG = {
    "Grayscale":  None,
    "Brightness": (0.0, 2.0, 1.0, False, 200),
    "Posterize":  (2, 16, 4, True, 14),
    "Contrast":   (0.0, 3.0, 1.0, False, 300),
    "Saturation": (0.0, 3.0, 1.0, False, 300),
    "Pixelate":   (2, 50, 10, True, 48),
    "Blur":       (1, 10, 2, True, 9),
    "Sharpness":   (0.0, 3.0, 1.0, False, 300),
    "Sepia":       None,
    "Threshold":   (0, 255, 128, True, 255),
    "Edge_detect": (0.0, 3.0, 1.0, False, 300),
    "Vignette":    (0.0, 3.0, 1.0, False, 100),
}


# Automatically derived from FILTER_CONFIG so you only ever edit values in one place.
FILTER_LIST = list(FILTER_CONFIG.keys())
BRIGHTNESS_FACTOR_RANGE = FILTER_CONFIG["Brightness"][:2]
POSTERIZE_LEVEL_RANGE   = FILTER_CONFIG["Posterize"][:2]
CONTRAST_FACTOR_RANGE   = FILTER_CONFIG["Contrast"][:2]
SATURATION_FACTOR_RANGE = FILTER_CONFIG["Saturation"][:2]
PIXELATION_FACTOR_RANGE = FILTER_CONFIG["Pixelate"][:2]
BLUR_FACTOR_RANGE       = FILTER_CONFIG["Blur"][:2]
SHARPNESS_FACTOR_RANGE  = FILTER_CONFIG["Sharpness"][:2]
THRESHOLD_FACTOR_RANGE  = FILTER_CONFIG["Threshold"][:2]
EDGE_DETECT_FACTOR_RANGE = FILTER_CONFIG["Edge_detect"][:2]
VIGNETTE_FACTOR_RANGE    = FILTER_CONFIG["Vignette"][:2] 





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
            buffered_image = filters.threshold(buffered_image, factor)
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