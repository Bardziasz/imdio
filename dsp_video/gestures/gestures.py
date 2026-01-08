import cv2 as cv
import math
import numpy as np

def get_matrix(hand_landmarks):

    if hand_landmarks is None:
        return []
    
    matrix=[]
    n=len(hand_landmarks)
    for i in range(n):
        x1=hand_landmarks[i].x
        y1=hand_landmarks[i].y

        for j in range(i+1,n):
            x2=hand_landmarks[j].x
            y2=hand_landmarks[j].y

            d=math.sqrt((x2-x1)**2+(y2-y1)**2)       
            matrix.append((i,j,d))
    return matrix


class CustomGesture:

    def __init__(self,name,num_frames):
        self.name=name
        self.num_frames=num_frames
        self.buffer=[]

    def update(self, matrix):
        if matrix is None:
            return  0
        # self.data = np.vstack([self.data, matrix]) matrix input will be fixed later
        if len(self.buffer) >=self.num_frames:
            flag=1
            self.buffer=[]
            return flag
        
        return 0



        




