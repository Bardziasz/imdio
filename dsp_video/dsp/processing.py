import cv2 as cv

def process_frame(frame):

    frame_gray=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)


    return frame_gray
