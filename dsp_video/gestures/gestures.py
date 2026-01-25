import cv2 as cv
import math
import numpy as np

#calculating landmarks distances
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
    return np.array(matrix)

#class containing gestures objects
class CustomGesture:

    def __init__(self,name,num_frames):
        self.name=name
        self.num_frames=num_frames #frames specified by the user
        self.frames_collected=0 # loop counter
        self.data =[] #buffer for storing the frames
        self.col_mean=[] 
        self.col_std=[]
        self.curr_score=0 

    def update(self, matrix):
        if matrix is None or len(matrix) != 210:
            return 0

        self.data.append(matrix)
        self.frames_collected += 1

        if self.frames_collected >= self.num_frames:
            self.frames_collected = 0
            return 1
        return 0

    def get_data(self):
        
        return np.array(self.data)
        
    def calculate_gesture(self):
   
        #gesture paramaters calculations

        self.data=np.array(self.data)
        (x,y)=self.data.shape
        
        for i in range(x):
                self.data[i,:]=self.data[i,:]/(self.data[i,0]+1e-6)   # data[i,0] is distance between WRIST-THUMB_CMC gestures/(palm_indexes.png) of i-th frame, choosen for normalisation

        for i in range(y):
                self.col_mean.append(np.mean(self.data[:,i])) #mean of column that has distances of specific points in every frame
                self.col_std.append(np.std(self.data[:,i])) #same but standard deviation

        return 0





        




