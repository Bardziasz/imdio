from camera.capture import read_camera
from calibration.calibrate import rectangle
from calibration.processing import soft_filter
from calibration.processing import hsv_filter
from histograms.plot import plot

from real_time.processing import tracking
from real_time.processing import filter_threshold

import time
import cv2 as cv
from matplotlib import pyplot as plt

def main():
    seconds=5
    start = time.time()

    for frame in read_camera(0):
        frame = cv.flip(frame,1)
        frame,sub_frame=rectangle(frame)
        cv.imshow("Camera",frame)
        
        key=cv.waitKey(1)
        if time.time()-start >= seconds:
            break
            cv.destroyAllWindows()
    
    frame=next(read_camera(0))
    frame = cv.flip(frame,1)
    frame,sub_frame=rectangle(frame)

    sub_frame=soft_filter(sub_frame)
    h,s,v,frame_skin,low,up=hsv_filter(sub_frame)
    
    for frame in read_camera(0):
        
        frame = cv.flip(frame,1)
        frame=tracking(low,up,frame)
        frame=filter_threshold(frame)
        cv.imshow("Processed",frame)
        
        key=cv.waitKey(1)
        if key == ord('s'):
            break
        if key == ord('p'):
            cv.waitKey(-1)

   
    
if __name__ == "__main__":
    main()        
        