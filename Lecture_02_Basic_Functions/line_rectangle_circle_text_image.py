from pickletools import uint8

import cv2
import numpy as np

#This is a grascale image no channel
# image = np.zeros((512,512))

image = np.zeros((512,512,3),np.uint8)
image[256:512,0:512] = 255,0,0

#Line
cv2.line(image,(100,300),(100,400),(0,255,0),3)
#Rectangle
cv2.rectangle(image,(0,0),(300,250),(0,255,0),-1)
#Circle
cv2.circle(image,(200,200),50,(255,255,0),-1)
#Text
cv2.putText(image,"Open CV",(200,200),cv2.FONT_HERSHEY_COMPLEX,1,(255,255,255),2)

cv2.imshow("Blank Image",image)
cv2.waitKey(0)
cv2.destroyAllWindows()