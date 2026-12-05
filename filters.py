##########################################################################################################################
##                                      filters shuold all be in this file                                              ## 
##########################################################################################################################
##          For any used constant plz put it as an uppercase like how it's done with the LUMINOSITY contant             ##
##########################################################################################################################


LUMINOSITY = [0.21, 0.72, 0.07]




def grayscale(image_in_2d:list, height:int, width:int):
    grayed_image_in_2d = []

    for r in range(height):
        row = []
        for c in range(width):
            pixel = 0

            for i in range(3):
                pixel += image_in_2d[r][c][i] * LUMINOSITY[i]

            val = round(pixel)
            row.append((val, val, val))
        grayed_image_in_2d.append(row)

    return grayed_image_in_2d

# TODO Blur effect

# TODO Sharpness effect

# TODO Brightness effect

# TODO Contrast effect

# TODO Saturation effect

# TODO Postraize effect

# TODO Edge detection
  
# TODO Pixelation effect
