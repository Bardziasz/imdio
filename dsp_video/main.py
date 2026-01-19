import cv2 as cv
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from camera.capture import read_camera
from gestures.gestures import get_matrix,CustomGesture
from gestures.check_gesture import check_gesture
from landmarks.model import result_callback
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
            frame,hand_landmarks = process_frame(frame,landmarker,gestures_buffer) #hand_landmarks are landmarks data
            matrix=get_matrix(hand_landmarks) #getting array with distanced from landmarks
            # frame=cv.flip(frame,1)
            cv.imshow("live", frame)

            #game input functions
            
            #'s' key stops program
            key= cv.waitKey(1) & 0xFF
            if key == ord('s'):
                break
            #'d' key starts cmd input for remembering gesture
            elif key == ord('d'):
                name, num_frames = input("Give the name of the gesture and number of frames: ").split()
                num_frames=int(num_frames)
                current_gest=CustomGesture(name,num_frames) #creating a gesture object
                flag_recording = True
                continue

            if flag_recording is True:
                flag=0
                flag=current_gest.update(matrix)
                if flag !=0:
                    current_gest.calculate_gesture()
                    gestures_buffer.append(current_gest)
                    current_gest=None
                    flag_recording = False

            #printing percentile of z-score in loop for error visibility
            error=check_gesture(matrix,gestures_buffer)
            if error != None:
                print(error)
            
        cv.destroyAllWindows()

if __name__ == "__main__":
    main()        
        