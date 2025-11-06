import cv2 as cv

def rescale(frame,scale =0.75):
        width=int(frame.shape[1]*scale)
        height=int(frame.shape[0]*scale)
        
        dimensions=(width,height)
        
        return cv.resize(frame,dimensions, interpolation = cv.INTER_AREA)

def readpar(capture):
        width=int(capture.get(cv.CAP_PROP_FRAME_WIDTH))
        height=int(capture.get(cv.CAP_PROP_FRAME_HEIGHT))

        return width, height