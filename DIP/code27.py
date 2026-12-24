# Find negative image of a grayscale image

from PIL import Image
import matplotlib.pyplot as plt
import numpy as np

#Step 1: Read the grayscale Image
img=Image.open("image11.jpg").convert("L")

#Step 2 : Convert image into numpy array
img_array=np.array(img)

#Step 3: Find the negative image
negative_image=255-img_array

#Step 4: Display original and negative image
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.imshow(img_array,cmap='gray')
plt.title("Original Grayscale Image")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(negative_image,cmap='gray')
plt.title("Negative Transformed Image")
plt.axis('off')

plt.show()

#Step 5 Save the transformed image
Image.fromarray(negative_image).save("negative_image.jpg")