# <center> **User Manual** </center>
---
## **Introduction**
**PollyJuice** is a lightweight Python image-filtering application built from scratch using **NumPy** matrix math, **Pillow** for file Input/Output, and **CustomTkinter** for desktop GUI. It also includes a full command-line interface ( **CLI** ).
## **1. Requirements & Installation**

- ##### **Python 3.10+**
- ##### **Required libraries :-** 
	- **Pillow :**
			*- To convert the images into a handy RGB tuples to make modifying the image easier.*
	- **NumPy :**
			- *To actually do the calculation for all the filter on the images.*
	- **CustomTkinter :**
			- *To make the GUI*
	- **os :**
			- *To validate the images paths (Default library, doesn't need installation).*
- ##### **The installation command :-**
	```
pip install customtkinter pillow numpy
	```
**Paste this command inside your terminal**
<br>
## **2. Filters Information**
##### **Grayscale :**
*Converts the image to black and white by replacing each pixel's RGB colors with a weighted gray value based on human brightness perception.*
##### **Brightness :** 
*Makes the image darker or lighter.*
##### **Posterize :** 
*Gives the image a stylized, flat-color look by reducing the number of color levels per channel to make it feel like a comic book.*
##### **Contrast :** 
*Adjusts how much light and dark areas stand out from each other by stretching or shrinking the difference.*
##### **Saturation :**
*Controls color intensity to make it (more muted) or (more vivid).*
##### **Pixelate :** 
*Creates a blocky, retro effect that is pixelated like a low resolution image.*
##### **Blur :** 
*Softens and smooths out details in the image.*
##### **Sharpness :** 
*Makes edges and fine details look crisper and clearer.*
##### **Sepia :** 
*Gives the image a warm, vintage brown tone.*
##### **Threshold :**
*Turns the image into pure black and white with no shades of gray.*
##### **Edge Detect :** 
*Highlights the outlines and boundaries inside the image.*
##### **Vignette :**
*Smoothly darkens the edges and corners while keeping the center bright.*
