import cv2 as cv
from landmarks.model import landmark_detection,landmark_drawing

def process_frame(frame,landmarker):

    latest=landmark_detection(frame,landmarker)
    if latest and latest.hand_landmarks:
        for hand_landmarks in latest.hand_landmarks:
            frame = landmark_drawing(hand_landmarks,frame)   
            
            return frame,hand_landmarks
    
    else:  
        return frame, None
    
