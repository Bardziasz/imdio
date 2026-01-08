import cv2 as cv
import time
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from camera.capture import read_camera
from gestures.matrix import get_matrix,save_input
from landmarks.model import landmark_detection,landmark_drawing,result_callback



options = vision.HandLandmarkerOptions(
        base_options=python.BaseOptions(model_asset_path="C:\Projects\Design_lab\imdio\dsp_video\hand_landmarker.task"),
        running_mode=vision.RunningMode.LIVE_STREAM,
        num_hands=2,
        min_hand_detection_confidence=0.5,
        min_hand_presence_confidence=0.5,
        min_tracking_confidence=0.5,
        result_callback=result_callback
    )

def main():
    with vision.HandLandmarker.create_from_options(options) as landmarker:
        matrix=[]
        for frame in read_camera(0):
            latest=landmark_detection(frame,landmarker)

            if latest and latest.hand_landmarks:
                    for hand_landmarks in latest.hand_landmarks:
                        frame = landmark_drawing(hand_landmarks,frame)
                        matrix=get_matrix(hand_landmarks)
                        

            frame = cv.flip(frame,1)    
            cv.imshow("Live", frame)

            if cv.waitKey(1) & 0xFF == ord('s'):
                break
            if cv.waitKey(1) & 0xFF == ord('q'):
                #save_input(matrix) 
                continue
                  
        cv.destroyAllWindows()

if __name__ == "__main__":
    main()        
        