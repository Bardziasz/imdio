import cv2 as cv
import time
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from camera.capture import read_camera
from gestures.gestures import get_matrix,CustomGesture
from landmarks.model import landmark_detection,landmark_drawing,result_callback
from camera.process_frame import process_frame


options = vision.HandLandmarkerOptions(
        base_options=python.BaseOptions(model_asset_path="C:\Projects\Design_lab\imdio\dsp_video\landmarks\hand_landmarker.task"),
        running_mode=vision.RunningMode.LIVE_STREAM,
        num_hands=1,
        min_hand_detection_confidence=0.5,
        min_hand_presence_confidence=0.5,
        min_tracking_confidence=0.5,
        result_callback=result_callback
    )

def main():
    gestures_buffer=[]  # buffer for gestures
    current_gest = None
    flag_recording = False

    with vision.HandLandmarker.create_from_options(options) as landmarker:
        for frame in read_camera(0):
            frame,hand_landmarks = process_frame(frame,landmarker)
            matrix=get_matrix(hand_landmarks)
            frame=cv.flip(frame,1)
            cv.imshow("live", frame)
            #game input functions
            
            
            key= cv.waitKey(1) & 0xFF

            if key == ord('s'):
                break

            elif key == ord('d'):
                name,num_frames=input("Give the name of the gesture and number of frames:").split()
                num_frames=int(num_frames)
                current_gest=CustomGesture(name,num_frames)
                flag_recording = True
                continue

            if flag_recording is True:
                flag=current_gest.update(matrix)
                if flag !=0:
                    gestures_buffer.append(current_gest)
                    current_gest=None
                    flag_recording = False
         


                
        cv.destroyAllWindows()

if __name__ == "__main__":
    main()        
        