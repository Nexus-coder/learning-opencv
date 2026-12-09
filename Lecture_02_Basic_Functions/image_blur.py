import cv2

#Read an image
image = cv2.imread("../Resources/Images/image1.jpg")

blurred_image = cv2.GaussianBlur(image,(7,7),0)

cv2.imshow("Input image", image)
cv2.imshow("Blurred Image",blurred_image)


cv2.destroyAllWindows()