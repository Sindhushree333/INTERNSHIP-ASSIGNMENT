# Image as Numbers

import cv2

# Load image
image = cv2.imread("sample.jpg")

# Print image shape
print("===== IMAGE SHAPE =====")
print(image.shape)

# Print pixel values
print("\n===== PIXEL VALUES =====")
print(image)

# Print channels
print("\n===== NUMBER OF CHANNELS =====")
print(image.shape[2])

# Explanation
print("\n===== EXPLANATION =====")
print("1. Shape represents height, width, and color channels.")
print("2. Pixel values represent color intensity.")
print("3. RGB images usually have 3 channels.")