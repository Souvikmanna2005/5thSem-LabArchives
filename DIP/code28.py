# Perform power law transformation of a gray scale image

from PIL import Image
import matplotlib.pyplot as plt
import numpy as np

#Step 1: Read the grayscale Image
img=Image.open("image11.jpg").convert("L")

#Step 2 : Convert image into numpy array
img_array=np.array(img)

#Step 3: Normalize pixel values between 0 and 1
normalized=img_array/255.0

#Step 4: Set gamma value
gamma=0.10

#Step 5: Apply power law transformation
power_image=255*(normalized**gamma)

#Step 6:Convert the result into uint8 format
power_image=np.uint8(power_image)

#Step 7: Display original and transformed images
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.imshow(img_array,cmap='gray')
plt.title("Original Grayscale Image")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(power_image,cmap='gray')
plt.title("Power Law Transformed Image")
plt.axis('off')

plt.show()

#Step 8 Save the transformed image
Image.fromarray(power_image).save("power_transformed.jpg")