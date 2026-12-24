#Display the histogram of a grayscale image
from PIL import Image
import matplotlib.pyplot as plt

#Read the image
img = Image.open('image11.jpg').convert('L')

#Convert the image to grayscale
gray_img=img.convert("L")

#Display the grayscale image
plt.figure(figsize=(8,4))

plt.subplot(1, 2, 1)
plt.imshow(gray_img, cmap='gray')
plt.title('Grayscale Image')
plt.axis('off')

#Get histogram
histogram=gray_img.histogram()

for intensity in range(256):
    print(intensity, "\t\t", histogram[intensity])

total_pixels = sum(histogram)

print("\nTotal Number of Pixels:",total_pixels)

#Display the histogram
plt.subplot(1, 2, 2)
plt.plot(histogram)
plt.title('Histogram')
plt.xlabel('Pixel Intensity')
plt.ylabel('Frequency')

plt.show()