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
            matrix.append((d))  
    return matrix


class CustomGesture:

    def __init__(self,name,num_frames):
        self.name=name
        self.num_frames=num_frames
        self.buffer=[]
        self.data =np.zeros(21)

    def update(self, matrix):
        if matrix is None:
            return  0
        self.data=np.vstack((self.data,matrix))
        if len(self.buffer) >=self.num_frames:
            flag=1
            self.buffer=[]
            return flag
        
    def get_data(self):
        return self.data
        

def calculate_gesture(data):
   #wszystkie obliczenia związane z gestami
   (x,y)=data.shape

   for i in range(x):
       data[i,:]=data[i,:]/data[i,8]   # data[i,8] to odległość między nadgarstkiem a pierwszym punktem środkowego palca i-tej klatki, jest wybrana jako odniesienie do normalizacji

   return 0





        




