import cv2 as cv
import functions as fun

capture=cv.VideoCapture("data/cat.mp4");

width, height = fun.readpar(capture)
#test
while True:

    isTrue,frame = capture.read()
    frame_resize=fun.rescale(frame,scale=0.40) #choosing size of an image


    cv.imshow('Video',frame_resize)
    if cv.waitKey(20) & 0xFF ==ord('s'):
        break
   

capture.release()
cv.destroyAllWindows()
cv.waitKey(0)