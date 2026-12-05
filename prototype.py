from PIL import Image
import numpy

file_name = input("File Name: ")

image = Image.open(file_name).convert("RGB") 

print(image)