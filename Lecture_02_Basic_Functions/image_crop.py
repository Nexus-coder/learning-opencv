import cv2

image = cv2.imread('../Resources/Images/image1.jpg')

height,width,scale = image.shape

croppedImage = image[height // 2 : height, width // 2 : width ]

cv2.imshow("Cropped",croppedImage)

cv2.waitKey(0)

cv2.destroyAllWindows()