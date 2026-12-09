import cv2

#Create a video capture object
cap = cv2.VideoCapture("../Resources/Videos/video1.mp4")

while True:
    ret,frame = cap.read()
    #ret tells us if we are able to read the frames successsfuly
    if ret:
        cv2.imshow("Image",frame)
        if cv2.waitKey(1000) & 0xFF == ord('q'):
            break
    else:
            break

#Release the video capture object
cap.release()

#Close all the frames
cv2.destroyAllWindows()

