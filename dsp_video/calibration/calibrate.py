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

# def calibrate(frame):

#     return frame
