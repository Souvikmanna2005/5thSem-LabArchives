# Perform logarithmic transformation of a grayscale image

from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Read the grayscale image
img = Image.open('kt_sir.jpeg').convert('L')

# Step 2: Convert image into NumPy Array
img_array = np.array(img)

# Step 3: Set the scaling constant
c = 7

# Step 4: Apply logarithmic transformation
log_image = c * np.log(1 + img_array)

# Step 5: Convert the result into uint8 format
log_image = np.uint8(log_image)

# Step 6: Display Original and Transformed Images
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(img_array, cmap='gray')
plt.title('Original Grayscale Image')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(log_image, cmap='gray')
plt.title('Logarithmic Transformed Image')
plt.axis('off')

plt.show()

# Step 7: Save the transformed image
Image.fromarray(log_image).save('log_transformed.jpg')
