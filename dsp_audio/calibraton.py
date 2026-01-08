#made by: Michał Świtalski
#imdio week eight, 06,01,2026

import time
import numpy
import rms as r

def calibrate(f_samples, frame_in):
    print("Calibration begins")
    
    print("Quiet sound first")
    input("Press Enter to start")
    print("Listening for 3 seconds")
    
    quiet_vals = []
    start_time = time.time()
    while time.time() - start_time < 3.0:
        frame = frame_in() 
        rms = r.calculate_rms(frame)
        if rms > 0:
            quiet_vals.append(rms)
            
    if not quiet_vals:
        print("No sound detected")
        avg_quiet = 50.0
    else:
        avg_quiet = numpy.mean(quiet_vals)
    
    min_threshold = avg_quiet * 0.90

    print("Now loud")
    input("Press Enter to start")
    print("Listening for 3 seconds")
    
    loud_vals = []
    start_time = time.time()
    while time.time() - start_time < 3.0:
        frame = frame_in()
        rms = r.calculate_rms(frame)
        if rms > 0:
            loud_vals.append(rms)
        
    if not loud_vals:
        print("No sound detected")
        avg_loud = 50.0
    else:
        avg_loud = numpy.mean(loud_vals)
    
    max_threshold = avg_loud * 1.10

    print("Calibration ends")
    
    return min_threshold, max_threshold