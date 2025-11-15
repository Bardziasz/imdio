import cv2 as cv
import numpy as np
def rectangle(frame):
    [height,width,channel]=frame.shape
    h=width//4
    w=height//4
    m=[height//2,width//2]

    sub_frame=frame[m[0]-h:m[0]+h, m[1]-w:m[1]+w]

    cv.rectangle(frame,(m[1]-w,m[0]-h),(m[1]+w,m[0]+h),(255,0,0),2)
    return frame,sub_frame

def calibrate(frame):
    

    return frame

def read_skin(frame):
    frame_hsv=cv.cvtColor(frame,cv.COLOR_BGR2HSV)
    h,s,v=cv.split(frame_hsv)

    hist_h=cv.calcHist([frame_hsv],[0],None,[180],[0,180])
    hist_s=cv.calcHist([frame_hsv],[1],None,[256],[0,256])
    hist_v=cv.calcHist([frame_hsv],[2],None,[256],[0,256])
    
    
    return hist_h,hist_s,hist_v