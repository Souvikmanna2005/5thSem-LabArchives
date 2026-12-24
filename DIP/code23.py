#take a grayscale images, then add gaussian noise, then reduce the noise using mean filter

from PIL import Image,ImageFilter
import numpy as np
import matplotlib.pyplot as plt

#Step 1: Read the grayscale image
img=Image.open('image11.jpg').convert("L")

#Step 2: Convert image into NumPy array
img_array=np.array(img)

#Step 3: Generate Gaussian Noise
mean=0
sigma=10
noise=np.random.normal(mean,sigma,img_array.shape)

#Step 4: Add Gaussian noise to the image
noisy_array=img_array+noise

#Step 5: Clip pixel values between 0 and 255
noisy_array=np.clip(noisy_array,0,255)

#Step 6: Convert noisy array into image
noisy_img=Image.fromarray(noisy_array.astype(np.uint8))

#Step 7: Apply 3x3 Mean Filter
filtered_img=noisy_img.filter(
    ImageFilter.Kernel(
        size=(3,3),
        kernel=[1,1,1,
        1,1,1,
        1,1,1],
        scale=9
    )
)

#Step 8: Display all three images
plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.imshow(img,cmap='gray')
plt.title('Original Image')
plt.axis('off')

plt.subplot(1,3,2)
plt.imshow(noisy_img,cmap='gray')
plt.title('Gaussian Noisy Image')
plt.axis('off')

plt.subplot(1,3,3)
plt.imshow(filtered_img,cmap='gray')
plt.title('Mean Filtered Image')
plt.axis('off')
plt.show()

# Step 9: Display histograms of all three images

plt.figure(figsize=(15,5))

# Histogram of Original Image
plt.subplot(1,3,1)
plt.hist(img_array.ravel(), bins=256, range=(0,256), color='green')
plt.title('Original Image Histogram')
plt.xlabel('Pixel Intensity')
plt.ylabel('Frequency')
plt.xlim(0,255)

# Histogram of Gaussian Noisy Image
plt.subplot(1,3,2)
plt.hist(np.array(noisy_img).ravel(), bins=256, range=(0,256), color='orange')
plt.title('Gaussian Noisy Image Histogram')
plt.xlabel('Pixel Intensity')
plt.ylabel('Frequency')
plt.xlim(0,255)

# Histogram of Mean Filtered Image
plt.subplot(1,3,3)
plt.hist(np.array(filtered_img).ravel(), bins=256, range=(0,256), color='red')
plt.title('Mean Filtered Image Histogram')
plt.xlabel('Pixel Intensity')
plt.ylabel('Frequency')
plt.xlim(0,255)

plt.tight_layout()
plt.show()