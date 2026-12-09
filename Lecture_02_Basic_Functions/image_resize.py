import cv2

image = cv2.imread('../Resources/Images/image5.jpg')


height ,width , scale = image.shape

print(height,width)

newHeight = height/2
newWidth = width/2

print("Width",newWidth)

imageResize = cv2.resize(image,(289,436))

cv2.imshow("Original",image)

cv2.imshow("Resized",imageResize)

cv2.waitKey(0)
cv2.destroyAllWindows()