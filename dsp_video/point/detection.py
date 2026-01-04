import mediapipe as mp
import cv2 as cv
from mediapipe.tasks.python import vision
from mediapipe.tasks.python import BaseOptions
options = vision.HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=vision.RunningMode.IMAGE,
    num_hands=1
)
detector = vision.HandLandmarker.create_from_options(options)

# Define simple connections like MediaPipe Hands
CONNECTIONS = [
    (0,1),(1,2),(2,3),(3,4),      # Thumb
    (0,5),(5,6),(6,7),(7,8),      # Index
    (0,9),(9,10),(10,11),(11,12), # Middle
    (0,13),(13,14),(14,15),(15,16), # Ring
    (0,17),(17,18),(18,19),(19,20)  # Pinky
]

def draw_hand_landmarks(frame, hand_landmarks):
    h, w, _ = frame.shape
    for lm in hand_landmarks.landmark:
        cx, cy = int(lm.x * w), int(lm.y * h)
        cv.circle(frame, (cx, cy), 5, (0, 255, 0), -1)
    for start, end in CONNECTIONS:
        x1, y1 = int(hand_landmarks.landmark[start].x * w), int(hand_landmarks.landmark[start].y * h)
        x2, y2 = int(hand_landmarks.landmark[end].x * w), int(hand_landmarks.landmark[end].y * h)
        cv.line(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)

def point_capture(frame):
    # Convert BGR to RGB for MediaPipe
    rgb_frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    
    # Detect hands
    result = detector.detect(rgb_frame)
    
    # Print landmarks and draw them
    if result.hand_landmarks:
        for hand in result.hand_landmarks:
            for lm in hand.landmark:
                print(lm.x, lm.y, lm.z)
            draw_hand_landmarks(frame, hand)
    
    return frame

# Example usage with webcam
cap = cv.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    annotated = point_capture(frame)
    cv.imshow("Hands", annotated)
    if cv.waitKey(1) & 0xFF == 27:  # Press Esc to exit
        break
cap.release()
cv.destroyAllWindows()





























# def point_capture(frame):
#     with mp_hands.Hands(min_detection_confidence=0.8,min_tracking_confidence=0.5) as hands:

#         frame = cv.cvtColor(frame.cvt.COLOR_BGR2RGB)
#         frame.flags.writeable = False
#         results = hands.process(frame)
#         frame.flags.writeable = True
#         frame= cv.cvtColor(frame.cvt.COLOR_BGB2BGR)

#         if results.multi_hand_landmarks:
#             for num, hand in enumerate(results.multi_hand_landmarks):
#                 mp.drawing.draw_landmarks(frame,hand,mp_hands.HAND_CONNECTIONS)

#         return frame
        


