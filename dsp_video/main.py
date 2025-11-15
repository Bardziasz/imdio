from camera.capture import read_camera
from camera.calibration import rectangle
from dsp.preprocessing import process_frame
from camera.calibration import read_skin

import cv2 as cv
from matplotlib import pyplot as plt

def main():
    image1=cv.imread(r"C:\Pobrane\av.jpg")
    image2=cv.imread(r"C:\Pobrane\xd.jpg")
    image3=cv.imread(r"C:\Pobrane\idk.jpg")
    hist_h1,hist_s1,hist_v1=read_skin(image1)
    hist_h2,hist_s2,hist_v2=read_skin(image2)
    hist_h3,hist_s3,hist_v3=read_skin(image3)

    plt.figure(figsize=(15,4))

    # Histogram H
    plt.subplot(1,3,1)
    plt.plot(hist_h1, color='r', label='Img1')
    plt.plot(hist_h2, color='g', label='Img2')
    plt.plot(hist_h3, color='b', label='Img3')
    plt.title("Histogram H (Hue)")
    plt.xlim([0,180])
    plt.legend()

    # Histogram S
    plt.subplot(1,3,2)
    plt.plot(hist_s1, color='r', label='Img1')
    plt.plot(hist_s2, color='g', label='Img2')
    plt.plot(hist_s3, color='b', label='Img3')
    plt.title("Histogram S (Saturation)")
    plt.xlim([0,256])
    plt.legend()

    # Histogram V
    plt.subplot(1,3,3)
    plt.plot(hist_v1, color='r', label='Img1')
    plt.plot(hist_v2, color='g', label='Img2')
    plt.plot(hist_v3, color='b', label='Img3')
    plt.title("Histogram V (Value)")
    plt.xlim([0,256])
    plt.legend()

    plt.tight_layout()
    plt.show()


    # i=1;
    # for frame in read_camera(0):
    #     frame = cv.flip(frame,1)
    #     if i==1:
            
    #         i=2
    #     second,sub_frame=rectangle(frame)
    #     processed=process_frame(sub_frame)
    #     cv.imshow("Original",frame)
    #     cv.imshow("Processed",processed)

    #     key=cv.waitKey(1)
    #     if key == ord('s'):
    #         break
    #     if key == ord('p'):
    #         cv.waitKey(-1)


    # cv.destroyAllWindows()
        

if __name__ == "__main__":
    main()        
        