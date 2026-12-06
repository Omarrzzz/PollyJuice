##########################################################################################################################
##                                      filters shuold all be in this file                                              ## 
##########################################################################################################################
##          For any used constant plz put it as an uppercase like how it's done with the LUMINOSITY contant             ##
##########################################################################################################################
import numpy as np

# Weight each RGB channel when calculating a pixel's gray value.
LUMINOSITY = [0.21, 0.72, 0.07]



def grayscale(image_in_2d:np.ndarray, height:int, width:int):
    grayed_image = np.zeros((height, width, 3), dtype=np.uint8,)

    # Give each pixel one weighted gray value, then copy it to all RGB channels.
    for r in range(height):
        for c in range(width):
            pixel = 0

            for i in range(3):
                pixel += image_in_2d[r, c, i] * LUMINOSITY[i]

            grayed_image[r, c] = round(pixel)
            
    return grayed_image

# TODO Blur effect

# TODO Sharpness effect


def brightness(image_in_matrix, factor:float):
    height = len(image_in_matrix)
    width = len(image_in_matrix[0])

    brightend_image = np.zeros((height, width, 3), dtype=np.uint8,)

    # Scale each channel and cap bright values at the maximum 8-bit value.
    for r in range(height):
        for c in range(width):
            red_pixel = min(255, image_in_matrix[r][c][0] * factor)
            green_pixel = min(255, image_in_matrix[r][c][1] * factor)
            blue_pixel = min(255, image_in_matrix[r][c][2] * factor)

            brightend_image[r, c] = red_pixel, green_pixel, blue_pixel

    return brightend_image

# TODO Contrast effect

# TODO Saturation effect

# TODO Postraize effect

# TODO Edge detection
  
# TODO Pixelation effect
