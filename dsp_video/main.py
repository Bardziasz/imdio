import cv2 as cv
import time
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from camera.capture import read_camera
from gestures.matrix import get_matrix

latest=None
matrix=np.ones((15,14))
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9,10), (10,11), (11,12),
    (9,13), (13,14), (14,15), (15,16),
    (13,17), (17,18), (18,19), (19,20),
    (0,17)
]

def result_callback(result, output_image, timestamp):
    global latest
    latest = result



options = vision.HandLandmarkerOptions(
    base_options=python.BaseOptions(model_asset_path="C:\Projects\Design_lab\imdio\dsp_video\point\hand_landmarker.task"),
    running_mode=vision.RunningMode.LIVE_STREAM,
    num_hands=2,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.5,
    result_callback=result_callback
)


with vision.HandLandmarker.create_from_options(options) as landmarker:
    for frame in read_camera(0):
        h, w, n = frame.shape

        # zmiana na typ obrazu do modelu
        frame_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB,data=frame_rgb)

        
        timestamp = int(time.time() * 1000)
        landmarker.detect_async(mp_image, timestamp)

        if latest and latest.hand_landmarks:
            for hand_landmarks in latest.hand_landmarks:
                
                for i, land in enumerate(hand_landmarks):
                    xc = int(land.x * w)
                    yc = int(land.y * h)
                    cv.circle(frame, (xc, yc), 5, (0, 255, 0), -1)

                # połączenia między landmarkami
                for i, end in HAND_CONNECTIONS:
                    x1 = int(hand_landmarks[i].x * w)
                    y1 = int(hand_landmarks[i].y * h)
                    x2 = int(hand_landmarks[end].x * w)
                    y2 = int(hand_landmarks[end].y * h)
                    cv.line(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)

                get_matrix(hand_landmarks,matrix)
        frame = cv.flip(frame,1)
        cv.imshow("Live", frame)
        if cv.waitKey(1) & 0xFF == ord('s'):
                break

cv.destroyAllWindows()
