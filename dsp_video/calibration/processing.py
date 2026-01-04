import cv2 as cv
import numpy as np

def soft_filter(frame):

   # zwiększenie koloru czerwonego
   # hsv=cv.cvtColor(frame,cv.COLOR_BGR2HSV)
   # h,s,v=cv.split(hsv)
   # mask_red= ((h<10) | (h>170))
   # s[mask_red]=np.clip(s[mask_red]*1.5,0,255)
   # hsv= cv.merge([h,s,v])
   # frame=cv.cvtColor(hsv,cv.COLOR_HSV2BGR)
   
   
   #proste filtry usuwające szum 
   frame=cv.GaussianBlur(frame, (5,5), cv.BORDER_DEFAULT)
   kernel = np.ones((5,5), np.uint8)
   frame = cv.erode(frame, kernel, iterations=1)
   frame = cv.dilate(frame, kernel, iterations=2)
   # frame_gray=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
   # ret,frame_proc=cv.threshold(frame_blur,125,255,cv.THRESH_BINARY)
   # frame_edges=cv.Canny(frame_blur,40,150)
   # ret, frame_otsu=cv.threshold(frame_blur,0,255,cv.THRESH_BINARY +cv.THRESH_OTSU)
   # print(ret)
   # hsv=cv.cvtColor(frame,cv.COLOR_BGR2HSV)
   # lower=np.array([0,30,60])
   # upper=np.array([20,150,255])
   # mask=cv.inRange(hsv,lower,upper)
   return frame

def hsv_filter(frame):
    
   frame_hsv=cv.cvtColor(frame,cv.COLOR_BGR2HSV)
   hist_h=cv.calcHist([frame_hsv],[0],None,[180],[0,180])
   
   
   peak = np.argmax(hist_h)
   delta=10
   hmin = ( peak - delta)  % 180
   hmax= ( peak + delta)  % 180
   
   if hmin < hmax:
      lower1=np.array([hmin,20,20]) # minimal value of saturation and volume - 50 and 80
      upper1 =np.array([hmax,256,256])
      mask=cv.inRange(frame_hsv,lower1, upper1)
      lower2 = np.array([0, 0, 0])
      upper2 = np.array([0, 0, 0])

   else:
      lower1=np.array([hmin,20,20])
      upper1=np.array([179,255,255])

      lower2=np.array([0,20,20])
      upper2=np.array([hmax,255,255])

      mask1=cv.inRange(frame_hsv,lower1,upper1)
      mask2=cv.inRange(frame_hsv,lower2,upper2)

      mask=cv.bitwise_or(mask1,mask2)


   frame_skin = cv.bitwise_and(frame,frame,mask=mask)

   return frame_skin,lower1,upper1,lower2,upper2





