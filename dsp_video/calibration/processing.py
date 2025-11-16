import cv2 as cv
import numpy as np

def preprocess_frame(frame):

   # frame_gray=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
   frame_blur=cv.GaussianBlur(frame, (5,5), cv.BORDER_DEFAULT)
   # ret,frame_proc=cv.threshold(frame_blur,125,255,cv.THRESH_BINARY)
   # frame_edges=cv.Canny(frame_blur,40,150)
   # ret, frame_otsu=cv.threshold(frame_blur,0,255,cv.THRESH_BINARY +cv.THRESH_OTSU)
   # print(ret)
   # hsv=cv.cvtColor(frame,cv.COLOR_BGR2HSV)
   # lower=np.array([0,30,60])
   # upper=np.array([20,150,255])
   # mask=cv.inRange(hsv,lower,upper)
   return frame_blur

def hsv_filtering(frame):
    
    frame_hsv=cv.cvtColor(frame,cv.COLOR_BGR2HSV)
    h,s,v=cv.split(frame_hsv)

    hist_h=cv.calcHist([frame_hsv],[0],None,[180],[0,180])
    hist_s=cv.calcHist([frame_hsv],[1],None,[256],[0,256])
    hist_v=cv.calcHist([frame_hsv],[2],None,[256],[0,256])
    

    peak = np.argmax(hist_h)
    delta=5
    hmin = ( peak - delta)  % 180
    hmax= ( peak + delta)  % 180
    lower=np.array([hmin,50,80])
    upper=np.array([hmax,256,256])
    mask=cv.inRange(frame_hsv,lower,upper)
    frame_skin = cv.bitwise_and(frame,frame,mask=mask)

    return hist_h,hist_s,hist_v,frame_skin

def post_hsv(frame):
   kernel = np.ones((5,5), np.uint8)
   frame = cv.erode(frame, kernel, iterations=1)
   frame = cv.dilate(frame, kernel, iterations=2)

   return frame

