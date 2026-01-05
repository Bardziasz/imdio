import cv2 as cv
import math



def get_matrix(hand_landmarks,matrix):
    
    n=len(hand_landmarks)
    for i in range(n):
        x1=hand_landmarks[i].x
        y1=hand_landmarks[i].y

        for j in range(i+1,n):
            x2=hand_landmarks[j].x
            y2=hand_landmarks[j].y

            d=math.sqrt((x2-x1)**2+(y2-y1)**2)       

            matrix.append((i,j,d))
    return 0


