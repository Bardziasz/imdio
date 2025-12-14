#made by: Michał Świtalski
#imdio week six, 14.12.2025

import numpy

def dtw(w_dic, w_stream):
    n, m = len(w_dic), len(w_stream)
    
    dtw_matrix = numpy.full((n + 1, m + 1), float('inf'))

    dtw_matrix[0, 0] = 0

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            # distance between the two frames
            # i-1 and j-1 because the matrix is 1-indexed, so that it doesn't break at 0
            cost = numpy.linalg.norm(w_dic[i-1] - w_stream[j-1])
            
            # Take the shortest path
            last_min = numpy.min([
                dtw_matrix[i-1, j], # insertion
                dtw_matrix[i, j-1], # deletion
                dtw_matrix[i-1, j-1] # match
            ])
            
            dtw_matrix[i, j] = cost + last_min
            
    # accumulated distance
    total_distance = dtw_matrix[n, m]
    
    # Normalization
    return total_distance / (n + m)