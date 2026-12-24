#Perform AND operation between two binary images 
from PIL import Image,ImageChops
import matplotlib.pyplot as plt

#Open two binary images
img1=Image.open('logical_op1.jpeg').convert('1')
img2=Image.open('logical_op2.jpeg').convert('1')

if img1.size != img2.size:
    img2 = img2.resize(img1.size)

#Perform AND operation
result = ImageChops.logical_and(img1, img2)

#Display the images
plt.subplot(1, 3, 1)
plt.imshow(img1, cmap='gray')
plt.title('Image 1')
plt.axis('off')

plt.subplot(1, 3, 2)
plt.imshow(img2, cmap='gray')
plt.title('Image 2')
plt.axis('off')

plt.subplot(1, 3, 3)
plt.imshow(result, cmap='gray')
plt.title('AND Result')
plt.axis('off')
plt.show()