from camera.capture import read_camera
from point.detection import point_capture
import cv2 as cv
from matplotlib import pyplot as plt

def main():
    

    for frame in read_camera(0):
        frame = cv.flip(frame,1)

        frame=point_capture(frame)
        
        cv.imshow("Frame",frame)
        key=cv.waitKey(1)
        if key == ord('s'):
            break
        if key == ord('p'):
            cv.waitKey(-1)

   
    
if __name__ == "__main__":
    main()        
        