#Perform NOT operation on a binary image

from PIL import Image,ImageChops
import matplotlib.pyplot as plt

#Open two binary images
img=Image.open('logical_op1.jpeg').convert('1')


#Perform NOT operation
result = ImageChops.invert(img)

#Display images
plt.figure(figsize=(8,4))

#Original Image
plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title('Original Image')
plt.axis('off')

#Result Image
plt.subplot(1, 2, 2)
plt.imshow(result, cmap='gray')
plt.title('NOT Result')
plt.axis('off')
plt.show()