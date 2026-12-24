# Perform histogram equalization of a grayscale image

from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Read the image
img = Image.open('biryani.jpeg')

# Step 2: Convert the image to grayscale
gray_img = img.convert('L')

# Convert PIL image to NumPy array
img_array = np.array(gray_img)

# Step 3: Calculate the histogram
histogram = gray_img.histogram()

# Step 4: Calculate total number of pixels
total_pixels = img_array.size

# Step 5: Calculate normalized histogram
normalized_histogram = np.array(histogram) / total_pixels

# Step 6: Calculate CDF (Cumulative Distribution Function)
cdf = np.cumsum(normalized_histogram)

# Step 7: Calculate new intensity values
new_intensity = np.round(cdf * 255).astype(np.uint8)

# Step 8: Replace old pixel values with new intensity values
equalized_array = new_intensity[img_array]

# Step 9: Convert NumPy array back to PIL image
equalized_img = Image.fromarray(equalized_array)

# Step 10: Calculate histogram of equalized image
equalized_histogram = equalized_img.histogram()

# Step 11: Display image and histogram
plt.figure(figsize=(12, 8))

# Original Image
plt.subplot(2, 2, 1)
plt.imshow(gray_img, cmap='gray')
plt.title('Original Image')
plt.axis('off')

# Original Histogram
plt.subplot(2, 2, 2)
plt.plot(histogram)
plt.title('Original Histogram')
plt.xlabel('Pixel Intensity')
plt.ylabel('Frequency')

# Equalized Image
plt.subplot(2, 2, 3)
plt.imshow(equalized_img, cmap='gray')
plt.title('Equalized Image')
plt.axis('off')

# Equalized Histogram
plt.subplot(2, 2, 4)
plt.plot(equalized_histogram)
plt.title('Equalized Histogram')
plt.xlabel('Pixel Intensity')
plt.ylabel('Frequency')

plt.tight_layout()
plt.show()
