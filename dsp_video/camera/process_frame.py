import cv2 as cv
from landmarks.model import landmark_detection,landmark_drawing,draw_gesture_info

#detecting landmarks and drawing them with gestures

def process_frame(frame,landmarker,gestures_buffer):

    latest=landmark_detection(frame,landmarker)
    if latest and latest.hand_landmarks:
        for hand_landmarks in latest.hand_landmarks:
            frame = landmark_drawing(hand_landmarks,frame)

            #saved gestures drawing
            if len(gestures_buffer) >0:
                for gesture in gestures_buffer:
                    frame =draw_gesture_info(frame,gestures_buffer)

            
            return frame,hand_landmarks
    
    else:  
        return frame, None
    
