import mediapipe as mp
import cv2 as cv
import time
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

#landmark detection using model and drawing functions

latest = None

HAND_CONNECTIONS_DRAW = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9,10), (10,11), (11,12),
    (9,13), (13,14), (14,15), (15,16),
    (13,17), (17,18), (18,19), (19,20),
    (0,17)
]


def result_callback(result, output_image, timestamp):  #function needs 3 arguments even though they are not used
    global latest
    latest = result

def landmark_detection(frame,landmarker):
    frame_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB,data=frame_rgb)
    timestamp = int(time.time() * 1000)
    landmarker.detect_async(mp_image, timestamp)
    return latest

def landmark_drawing(hand_landmarks,frame):
    h, w, n = frame.shape

    for i, land in enumerate(hand_landmarks):
        xc = int(land.x * w)
        yc = int(land.y * h)
        cv.circle(frame, (xc, yc), 5, (0, 255, 0), -1)
                    # połączenia między landmarkami
    for i, end in HAND_CONNECTIONS_DRAW:
        x1 = int(hand_landmarks[i].x * w)
        y1 = int(hand_landmarks[i].y * h)
        x2 = int(hand_landmarks[end].x * w)
        y2 = int(hand_landmarks[end].y * h)
        cv.line(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
    return frame
    
def draw_gesture_info(frame, gestures_buffer, start_pos=(30, 40)):
    x, y = start_pos
    for i, gesture in enumerate(gestures_buffer):
        text = f"{gesture.name}  ({gesture.curr_score:.2f})"
        cv.putText(frame, text, (x, y + i*30),
                   cv.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2, cv.LINE_AA)
    return frame
