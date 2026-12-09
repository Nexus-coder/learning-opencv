#Image erosion in teh opposite of dilation
#it is used to reduce the thickness of the edges in an image

import cv2
import numpy as np

image = cv2.imread('../Resources/Images/image5.jpg')

#Edge detection using the Canny edge Detector
imageCanny = cv2.Canny(image,100,100)

#Dilation
kernel = np.ones((5,5),np.uint8)

imageDilation = cv2.dilate(imageCanny,kernel,iterations=1)

imageErosion = cv2.erode(imageDilation,kernel,iterations=1)

cv2.imshow("Dilated Image",imageDilation)

cv2.imshow("Eroded Image",imageErosion)

cv2.waitKey(0)

cv2.destroyAllWindows()