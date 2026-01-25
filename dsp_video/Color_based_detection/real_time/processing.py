import cv2 as cv 
import numpy as np

def tracking(low1,up1,low2,up2,frame):

    frame=cv.cvtColor(frame,cv.COLOR_BGR2HSV)
    mask1=cv.inRange(frame,low1,up1)
    mask2=cv.inRange(frame,low2,up2)
    mask=cv.bitwise_or(mask1,mask2)
    frame_skin=cv.bitwise_and(frame,frame,mask=mask)

    frame=cv.cvtColor(frame_skin,cv.COLOR_HSV2BGR)
    B,G,R = cv.split(frame)
    B = B.astype(float)
    G = G.astype(float)
    R = R.astype(float)
   
    B[B==0]=1e-6
    G[G==0]=1e-6
    B_div=R/B
    G_div=R/G

    mask= (G_div >=1) & (B_div >=1)
    empty=np.zeros_like(frame)
    empty[mask]=frame[mask]
    frame_skin=empty

    return frame_skin

def filter_threshold(frame):

    kernel1 = np.ones((5,5), np.uint8)
    frame = cv.erode(frame, kernel1, iterations=1)
    frame = cv.dilate(frame, kernel1, iterations=1)
    frame[:,:,2]=np.clip(frame[:,:,2]*1.5,0,255) #increasing red color
    frame = cv.cvtColor(frame,cv.COLOR_HSV2BGR)
    frame = cv.cvtColor(frame,cv.COLOR_BGR2GRAY)

    frame = cv.medianBlur(frame, 5)
    frame = cv.bilateralFilter(frame, 9, 75, 75)
    ret, frame=cv.threshold(frame,0,255,cv.THRESH_BINARY +cv.THRESH_OTSU) #algorytm otsu
    
    return frame

