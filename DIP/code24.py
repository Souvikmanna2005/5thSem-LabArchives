#Take a grayscale image, then add salt and pepper noise, then reduce the noise using median filter

from PIL import Image,ImageFilter
import matplotlib.pyplot as plt
import numpy as np

#Step 1: Read the grayscale image
img=Image.open('image11.jpg').convert("L")

#Step 2: Convert image into NumPy array
img_array=np.array(img)

#Step 3: Generate Salt and Pepper Noise
noisy_array=img_array.copy()

#Set noise percentage
noise_ratio=0.05

#Generate random numbers
random_matrix=np.random.random(noisy_array.shape)

#Add Salt Noise (White pixels)
noisy_array[random_matrix<noise_ratio/2]=255

#Add Pepper Noise (Black pixels)
noisy_array[random_matrix>1-noise_ratio/2]=0

#Step 4: Convert noisy array into Pillow image
noisy_img=Image.fromarray(noisy_array.astype(np.uint8))

#Step 5: Apply Median Filter
filtered_img=noisy_img.filter(ImageFilter.MedianFilter(size=3))

#Step 6: Display all three images
plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.imshow(img,cmap='gray')
plt.title('Original Image')
plt.axis('off')

plt.subplot(1,3,2)
plt.imshow(noisy_img,cmap='gray')
plt.title('Salt and Pepper Noise')
plt.axis('off')

plt.subplot(1,3,3)
plt.imshow(filtered_img,cmap='gray')
plt.title('Median Filtered Image')
plt.axis('off')
plt.show()

# Step 7: Display Histograms
plt.figure(figsize=(15, 4))

plt.subplot(1, 3, 1)
plt.hist(img_array.ravel(), bins=256, range=(0, 256), color='gray')
plt.title('Original Image Histogram')
plt.xlabel('Pixel Intensity')
plt.ylabel('Frequency')

plt.subplot(1, 3, 2)
plt.hist(noisy_array.ravel(), bins=256, range=(0, 256), color='red')
plt.title('Salt and Pepper Noise Histogram')
plt.xlabel('Pixel Intensity')
plt.ylabel('Frequency')

plt.subplot(1, 3, 3)
filtered_array = np.array(filtered_img)
plt.hist(filtered_array.ravel(), bins=256, range=(0, 256), color='green')
plt.title('Median Filtered Image Histogram')
plt.xlabel('Pixel Intensity')
plt.ylabel('Frequency')

plt.tight_layout()
plt.show()