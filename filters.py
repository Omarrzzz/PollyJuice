##########################################################################################################################
##                                      filters shuold all be in this file                                              ## 
##########################################################################################################################
##          For any used constant plz put it as an uppercase like how it's done with the LUMINOSITY contant             ##
##########################################################################################################################
import numpy as np

# Weight each RGB channel when calculating a pixel's gray value.
LUMINOSITY = [0.21, 0.72, 0.07]
# Total possible values per 8-bit RGB channel
MAX_COLOR_VALUE = 256
# The start point used as a pivot when increasing or decreasing contrast
MID_GRAY = 128
# The range of values the user could pick to detemine the intensity of the blur
BLUR_RADIUS_RANGE = (1, 10)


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



def contrast(image_in_matrix, factor: float):
    height = len(image_in_matrix)
    width = len(image_in_matrix[0])
            
    contrasted_image = np.zeros((height, width, 3), dtype=np.uint8)
    # increasing or decreasing each channel distance from MID_GRAY and clamp from 0-255.
    for r in range(height):
        for c in range(width):
            red_pixel = max(0, min(255, int(MID_GRAY + factor * (int(image_in_matrix[r][c][0]) - MID_GRAY))))
            green_pixel = max(0, min(255, int(MID_GRAY + factor * (int(image_in_matrix[r][c][1]) - MID_GRAY))))
            blue_pixel = max(0, min(255, int(MID_GRAY + factor * (int(image_in_matrix[r][c][2]) - MID_GRAY))))
            
            contrasted_image[r, c] = red_pixel, green_pixel, blue_pixel

    return contrasted_image




def saturation(image_in_matrix, factor: float):
    height = len(image_in_matrix)
    width = len(image_in_matrix[0])

    saturated_image = np.zeros((height,width, 3), dtype=np.uint8)

    for r in range(height):
        for c in range(width):
            # Takes the RGB value earlier to make equations on it
            r_val = round(image_in_matrix[r][c][0])
            g_val = round(image_in_matrix[r][c][1])
            b_val = round(image_in_matrix[r][c][2])

            # Calculates the grayscale to find how far the pixel from the mid gray
            gray = r_val * LUMINOSITY[0] + g_val * LUMINOSITY[1] + b_val * LUMINOSITY[2]
            
            # The Saturation effect it self, New values = gray + factor * (Old values - gray)
            red_pixel = max(0, min(255, int(gray + factor * (r_val - gray))))
            green_pixel = max(0, min(255, int(gray + factor * (g_val - gray))))
            blue_pixel = max(0, min(255, int(gray + factor * (b_val - gray))))

            saturated_image[r, c] = red_pixel, green_pixel, blue_pixel
    
    return saturated_image




def posterize(image_in_matrix, levels):
    height = len(image_in_matrix)
    width = len(image_in_matrix[0])
    
    posterized_image = np.zeros((height, width, 3), dtype=np.uint8)
    # Calculate the bucket size for each allowed color level.
    levels = max(1, round(levels))
    step = MAX_COLOR_VALUE // levels
    # Snap each RGB channel down to the nearest step multiple.
    for r in range(height):
        for c in range(width):
            red_pixel = (image_in_matrix[r][c][0] // step) * step
            green_pixel = (image_in_matrix[r][c][1] // step) * step
            blue_pixel = (image_in_matrix[r][c][2] // step) * step

            posterized_image[r, c] = red_pixel, green_pixel, blue_pixel
    
    return posterized_image




def pixelate(image_in_matrix, block_size):
    height = len(image_in_matrix)
    width = len(image_in_matrix[0])

    pixelated_image = np.zeros((height, width, 3), dtype=np.uint8)
    # The block_size is the group of pixel that is taken depending on the intensity of the filter
    block_size = max(1, round(block_size))

    # Jumps across the image in block_size.
    for r in range(0, height, block_size):
        for c in range(0, width, block_size):
            block_end_r = min(r + block_size, height)
            block_end_c = min(c + block_size, width)
            # fills each block with its mean RGB color
            block = image_in_matrix[r:block_end_r, c:block_end_c]
            avg_color = block.mean(axis=(0, 1)).astype(np.uint8)

            pixelated_image[r:block_end_r, c:block_end_c] = avg_color

    return pixelated_image




def blur(image_in_matrix, radius):
    height = len(image_in_matrix)
    width = len(image_in_matrix[0])

    blurred_image = np.zeros((height, width, 3), dtype=np.uint8)
    radius = max(1, round(radius))

    # Average each pixel's surrounding Area within the given radius
    for r in range(height):
        for c in range(width):
            # Putting the limits (like borders) of the one radius
            top = max(0, r - radius)
            bottom = min(height, r + radius + 1)
            left = max(0, c - radius)
            right = min(width, c + radius + 1)
    
            # Treat the radius as a window (or block)
            window = image_in_matrix[top:bottom, left:right]
    
            # Making the blur effect by taking the average color
            blurred_image[r, c] = window.mean(axis=(0, 1)).astype(np.uint8)

    return blurred_image





# TODO Edge detection




# TODO Sharpness effect