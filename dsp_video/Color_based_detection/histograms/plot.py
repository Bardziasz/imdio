import matplotlib.pyplot as plt
import cv2 as cv

def plot():
    # function used for plotting hues for multipple images, used only for earlier research
    for p in paths:
         frame = cv.imread(p)
         h,s,v,frame_skin=hsv_filter(frame)
         hist_list.append((h,s,v,p))
         images.append(frame)
         plot_hist(hist_list)

    for i, img in enumerate(images):
         scaled=cv.resize(img,None,fx=0.5,fy=0.5)
         cv.imshow(f'{i}',scaled)
    

def plot_hist(frame):
    plt.ion()
    frame_hsv=cv.cvtColor(frame,cv.COLOR_BGR2HSV)
    #histogram of image's hue
    hist_h=cv.calcHist([frame_hsv],[0],None,[180],[0,180])

    plt.figure("Hue")
    plt.plot(hist_h,label="Hue")
    plt.title("Hue")
    plt.legend()

    plt.show()
    plt.pause(0.001)
        
  
    return 0
    