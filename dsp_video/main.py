from camera.capture import read_camera
from dsp.processing import process_frame
import cv2 as cv


def main():
    
    for frame in read_camera(0):
        processed=process_frame(frame)

        cv.imshow("Original",frame)
        cv.imshow("Processed",processed)

        if cv.waitKey(1) & 0xFF ==ord('s'):  
            break
    cv.destroyAllWindows()
        

if __name__ == "__main__":
    main()        
        