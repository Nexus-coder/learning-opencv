import cv2
import numpy as np

#Read Image from disk

image = cv2.imread('../Resources/Images/image5.jpg')

#Detect the image using canny edge detector
imageCanny = cv2.Canny(image,100,100)

#Dilation to increase the thickness of our edges
kernel = np.ones((5,5),np.uint8)

imageDilation = cv2.dilate(imageCanny,kernel,iterations=1)

cv2.imshow("Edge Detection",imageCanny)

#increase the thickness using image dilation

cv2.imshow("Image Dilated",imageDilation)


cv2.waitKey(0)
cv2.destroyAllWindows()