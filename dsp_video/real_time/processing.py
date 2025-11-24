import cv2 as cv 
import numpy as np

def tracking(low,up,frame):
    frame=cv.cvtColor(frame,cv.COLOR_BGR2HSV)
    mask=cv.inRange(frame,low,up)
    frame_skin=cv.bitwise_and(frame,frame,mask=mask)

    return frame_skin

def filter_threshold(frame):


    
    kernel1 = np.ones((5,5), np.uint8)
    frame = cv.erode(frame, kernel1, iterations=1)
    frame = cv.dilate(frame, kernel1, iterations=1)
    frame[:,:,2]=np.clip(frame[:,:,2]*1.5,0,255)
    frame = cv.cvtColor(frame,cv.COLOR_HSV2BGR)
    frame = cv.cvtColor(frame,cv.COLOR_BGR2GRAY)

    

    # ret, frame=cv.threshold(frame,0,255,cv.THRESH_BINARY +cv.THRESH_OTSU) #algorytm otsu

    return frame

