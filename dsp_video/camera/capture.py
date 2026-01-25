import cv2 as cv

#camera capture and resizing

def read_camera(video):
    capture=cv.VideoCapture(video);
    if not capture.isOpened():
        print("error, no capture opened")
        return
        
    while True:
        isTrue,frame = capture.read()
        frame_resize=rescale(frame,scale=0.70) #choosing size of an image
        if not isTrue:
            break
        yield frame_resize # yield instead of return for returning every frame

    capture.release()

    
def rescale(frame,scale =0.75):
        if frame is None:
             return None
        width=int(frame.shape[1]*scale)
        height=int(frame.shape[0]*scale)
        
        dimensions=(width,height)
        
        return cv.resize(frame,dimensions, interpolation = cv.INTER_AREA)

