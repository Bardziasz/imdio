import cv2 as cv
import numpy as np

def process_frame(frame):
   frame_gray=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
   frame_blur=cv.GaussianBlur(frame_gray, (5,5), cv.BORDER_DEFAULT)
   # ret,frame_proc=cv.threshold(frame_blur,125,255,cv.THRESH_BINARY)
   # frame_edges=cv.Canny(frame_blur,40,150)
   ret, frame_otsu=cv.threshold(frame_blur,0,255,cv.THRESH_BINARY +cv.THRESH_OTSU)
   # print(ret)

   # hsv=cv.cvtColor(frame,cv.COLOR_BGR2HSV)
   # lower=np.array([0,30,60])
   # upper=np.array([20,150,255])
   # mask=cv.inRange(hsv,lower,upper)
   return frame_otsu
