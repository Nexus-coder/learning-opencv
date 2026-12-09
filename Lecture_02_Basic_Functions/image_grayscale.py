import cv2

img = cv2.imread("../Resources/Images/image1.jpg")

grayscale_img = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

cv2.imshow("Original Image",img)
cv2.imshow("Grayscale Image",grayscale_img)

cv2.waitKey(0)

cv2.destroyAllWindows()