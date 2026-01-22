import numpy as  np

#math regarding gestures is done here

#important distances of landmarks that are more susceptible to changes of palm's rotation and position
tip_tip_index = [70, 74, 78, 82, 138, 142, 146, 190, 194]
tip_wrist_index = [3, 7, 11, 15, 19]
finger_distance_index = [89, 107, 124,143, 160, 176,185, 201,203]
thum_finger_index = [67, 68, 69, 70, 74, 78, 82]

distances_index= [tip_tip_index+tip_wrist_index+finger_distance_index+thum_finger_index]

z_threshold_important_distances= 13 #threshold chosen for gesture recognition

def check_gesture(matrix,gestures_buffer):
    error=[]
    if len(matrix)==210 and len(gestures_buffer) >=1:
        norm_matrix=matrix/ (matrix[0]+1e-6)    # data[0] is distance between WRIST-THUMB_CMC gestures/(palm_indexes.png) choosen for normalisation, most of the time its stable for every gestures
        for gesture in gestures_buffer:

            z_score= np.abs(norm_matrix - gesture.col_mean) / gesture.col_std
            z_percentile = np.percentile(z_score[distances_index],90) 

            gesture.curr_score=z_percentile
            check = z_percentile < z_threshold_important_distances
            error.append((gesture.name,check))
        return error
    else:
        return None