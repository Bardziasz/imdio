#made by: Michał Świtalski
#imdio week eight, 06,01,2026

import numpy

def calculate_rms(frame):
    data = frame.astype(numpy.float64) #because we square, so it doesn't overflow
    rms = numpy.sqrt(numpy.mean(data**2))
    return rms