from camera.capture import read_camera
from calibration.calibrate import rectangle
from calibration.processing import soft_filter
from calibration.processing import hsv_filter
from histograms.plot import plot_hist


from real_time.processing import tracking
from real_time.processing import filter_threshold

import time
import cv2 as cv
from matplotlib import pyplot as plt

def main():
    seconds=7 #choose time before software takes snapshot of frame
    start = time.time()

    #calibration
    for frame in read_camera(0):
        frame = cv.flip(frame,1)
        frame,sub_frame=rectangle(frame)
        cv.imshow("Camera",frame)
        
        key=cv.waitKey(1)
        if time.time()-start >= seconds:
            break
            cv.destroyAllWindows()

    #snapshot of latest frame
    frame=next(read_camera(0))
    frame = cv.flip(frame,1)
    frame,sub_frame=rectangle(frame)

    sub_frame=soft_filter(sub_frame)
    plot_hist(sub_frame)
    frame_calibrated,low1,up1,low2,up2=hsv_filter(sub_frame)

    #time
    for frame in read_camera(0):
        frame = cv.flip(frame,1)
        frame_normal = frame

        frame=tracking(low1,up1,low2,up2,frame)
        frame=filter_threshold(frame)
        
        cv.imshow("Processed",frame)
        cv.imshow("Normal",frame_normal)
        key=cv.waitKey(1)
        if key == ord('s'):
            break
        if key == ord('p'):
            cv.waitKey(-1)

if __name__ == "__main__":
    main()        
        