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
    return np.array(matrix)

def check_gesture(matrix,gestures_buffer):
    error=[]
    if len(matrix)==210 and len(gestures_buffer) >=1:
        norm_matrix=matrix/ (matrix[8]+1e-6)
        for i,gesture in enumerate(gestures_buffer):
            error_array= np.abs(norm_matrix - gesture.col_mean) / gesture.col_std 
            error.append(np.mean(error_array))
        return error
    else:
        return None

class CustomGesture:

    def __init__(self,name,num_frames):
        self.name=name
        self.num_frames=num_frames
        self.frames_collected=0 # loop counter
        self.data =[] #buffer for storing the frames
        self.col_mean=[]
        self.col_std=[]

    def update(self, matrix):
        if matrix is None:
            return  0
        
        self.data.append(matrix) # add data
        self.frames_collected+=1# add counter 

        if self.frames_collected >=self.num_frames:
            self.frames_collected=0
            return 1
        return 0
        
    def get_data(self):
        
        return np.array(self.data)
        
    def calculate_gesture(self):
   
        #wszystkie obliczenia związane z gestami
        self.data=np.array(self.data)
        (x,y)=self.data.shape
        
        for i in range(x):
                self.data[i,:]=self.data[i,:]/(self.data[i,8]+1e-6)   # data[i,8] to odległość między nadgarstkiem a pierwszym punktem środkowego palca i-tej klatki, jest wybrana jako odniesienie do normalizacji

        for i in range(y):
                self.col_mean.append(np.mean(self.data[:,i])) #mean of column that has distances of specific points in every frame
                self.col_std.append(np.std(self.data[:,i])) #same but  standard deviation

        return 0





        




