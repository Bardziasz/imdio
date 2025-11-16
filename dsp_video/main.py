from camera.capture import read_camera
from calibration.calibrate import rectangle
from calibration.processing import preprocess_frame
from calibration.processing import post_hsv
from calibration.processing import hsv_filtering
from histograms.plot import plot_hist


import time
import cv2 as cv
from matplotlib import pyplot as plt

def main():

    seconds=6
    start = time.time()

    for frame in read_camera(0):
        frame = cv.flip(frame,1)
        frame,sub_frame=rectangle(frame)
        cv.imshow("Camera",frame)
        
        key=cv.waitKey(1)
        if time.time()-start >= seconds:
            break
    
    frame=next(read_camera(0))
    frame = cv.flip(frame,1)
    frame,sub_frame=rectangle(frame)

    h,s,v,frame_skin=hsv_filtering(sub_frame)
    frame_post=post_hsv(frame_skin)
        
    cv.imshow("Processed",frame_post)
    cv.waitKey(0)

    # cv.destroyAllWindows()


    # paths = [
    #     r"camera/data/hand (1).jpg", r"camera/data/hand (2).jpg", r"camera/data/hand (3).jpg",
    #     r"camera/data/hand (4).jpg", r"camera/data/hand (5).jpg", r"camera/data/hand (6).jpg",
    #     r"camera/data/hand (7).jpg", r"camera/data/hand (8).jpg", r"camera/data/hand (9).jpg",
    #     ]
    # images=[] 
    # hist_list=[]
    # for p in paths:
    #     frame = cv.imread(p)
    #     h,s,v,frame_skin=hsv_filtering(frame)
    #     frame_post=post_hsv(frame_skin)
    #     hist_list.append((h,s,v,p))
    #     images.append(frame_post)
    # plot_hist(hist_list)

    # for i, img in enumerate(images):
    #     scaled=cv.resize(img,None,fx=0.5,fy=0.5)
    #     cv.imshow(f'{i}',scaled)
    
    # cv.waitKey(0)
    # cv.destroyAllWindows()
    
    
if __name__ == "__main__":
    main()        
        