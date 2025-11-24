from calibration.processing import hsv_filter

import matplotlib.pyplot as plt
import cv2 as cv

def plot_hist(hist_list):


    plt.figure("Hue")
    for i, (h,s,v,p) in enumerate(hist_list):
        plt.plot(h,label=f'H{i}{p}')
        plt.title("Hue")
        plt.legend()
        
    plt.figure("Saturation")
    for i, (h,s,v,p) in enumerate(hist_list):
        plt.plot(s,label=f'S{i}{p}')
        plt.title("Saturation")
        plt.legend()
        
    plt.figure("Volume")
    for i, (h,s,v,p) in enumerate(hist_list):
        plt.plot(v,label=f'V{i}{p}')
        plt.title("Volume")
        plt.legend()
    
    plt.show()

def plot():
    paths = [
        r"data/hand (1).jpg", r"data/hand (2).jpg",
        ]
    images=[] 
    hist_list=[]
    for p in paths:
        frame = cv.imread(p)
        h,s,v,frame_skin=hsv_filter(frame)
        hist_list.append((h,s,v,p))
        images.append(frame)
    plot_hist(hist_list)

    for i, img in enumerate(images):
        scaled=cv.resize(img,None,fx=0.5,fy=0.5)
        cv.imshow(f'{i}',scaled)
    
    cv.waitKey(0)
    cv.destroyAllWindows()

    return 0
    