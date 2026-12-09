import cv2

#Read the image
image = cv2.imread('../Resources/Images/image5.jpg')

imageCanny = cv2.Canny(image,100,100)

cv2.imshow("Original Image",image)

cv2.imshow("Edge Detector",imageCanny)

cv2.waitKey(0)

cv2.destroyAllWindows()