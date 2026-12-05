from PIL import Image
import numpy

file_name = input("File Name: ").strip()

image = Image.open(file_name).convert("RGB") 

print(image)

print(67)

print("HI")