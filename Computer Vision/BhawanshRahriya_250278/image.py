


import cv2 as cv
import sys
import numpy as np

img = cv.imread("image.jpeg")

if img is None:
    sys.exit("Could not read the image.")





redrgb=cv.cvtColor(img,cv.COLOR_BGR2RGB)


    # Threshold the HSV image to get only blue colors
lower_red1 = np.array([30, 5, 0])
upper_red1 = np.array([255,45, 45])
mask1 = cv.inRange(redrgb, lower_red1, upper_red1)
res = cv.bitwise_and(img,img, mask= mask1)
cv.imshow('res',res)

cv.imwrite("res.jpg",res)


img = res
# img=cv.cvtColor(img,cv.IMREAD_GRAYSCALE)


from matplotlib import pyplot as plt


edges = cv.Canny(res,60,200)

plt.subplot(121),plt.imshow(img,cmap = 'gray')
plt.title('Original Image'), plt.xticks([]), plt.yticks([])
plt.subplot(122),plt.imshow(edges,cmap = 'gray')
plt.title('Edge Image'), plt.xticks([]), plt.yticks([])

plt.show()















