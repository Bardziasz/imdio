#made by: Michał Świtalski
#imdio week three, 22.11.2025

#edited 23.11.2025, 15.12.2025, 6.01,2026, 8.01.2026, 21.01.2026, 22.01.2026, 25.01.2026

import vad
import sounddevice as sddev
import numpy
import cleaning_f
import normalization_f
from queue import Queue, Empty
import plotting
import playback
#####
import calibraton
import rms
import scoring
#####
from mfcc_f import extract_mfcc
from dtw import dtw


import time as ptime


f_duration = 0.05   #frame duration 50 ms
fs = 16000      #sampling rate (Hz)
channel = 1
f_samples = 512 #for silero vad

inside_word = False
silent_fr_count = 0
word_frames = []
word_scores = [] #####
prev_mfcc = None ##### none because for the first one theres no prev one

words_q = Queue()
control_q = Queue()

dtw_threshold = 50 # max acceptable DTW distance

template_mfccs = []

counter = 0 ############################################################################################################### #++




def get_control(timeout=0.0):
    try:
        return control_q.get(timeout=timeout)
    except Empty:
        return None


#####
stream_cal = sddev.InputStream( samplerate=fs,
                                blocksize=f_samples,
                                channels=channel,
                                dtype='int16'
)
stream_cal.start()

def frame_in():
    frame, _ = stream_cal.read(f_samples)
    return frame[:, 0].copy()

min_th, max_th = calibraton.calibrate(512, frame_in)
stream_cal.stop()
stream_cal.close()
#####


def callback(indata, frames, time, status):
    global inside_word, silent_fr_count, word_frames, words_q, word_scores, prev_mfcc, counter, template_mfccs #####  #++
    if status:
        print(status)
    frame = indata[:, 0].copy()

    if vad.vad(frame):
        if not inside_word:
            inside_word = True
            silent_fr_count = 0
            word_frames = []
            word_scores = [] #####
            print("word starts")
        word_frames.append(frame)
        #####
        r = rms.calculate_rms(frame)
        score = scoring.get_game_score(frame, min_th, max_th)
        word_scores.append(score)
        #####
    else:
        silent_fr_count += 1
        if silent_fr_count >= 10:     #how many empty frames to recognize it as end of speech
            inside_word = False
            silent_fr_count = 0
            
            if len(word_frames) >= 5:    #how many filled frames to recognize it as a word
                word = numpy.concatenate(word_frames)
                word_frames = []
                print("word ends")

                curr_mfcc = extract_mfcc(word, fs=fs, n_mfcc=13)

                if counter < 2:
                    print(f"Recorded command number {counter + 1}")
                    template_mfccs.append(curr_mfcc)  #++
                    counter += 1
                else:

                    #####
                    avg_score = 0.0
                    if word_scores:
                        avg_score = sum(word_scores) / len(word_scores)
                        print(f"AVG SCORE: {avg_score:.1f}")
                    #####

                    word_id = -1
                    if len(template_mfccs) >= 2:
                        dist1 = dtw(template_mfccs[0], curr_mfcc)
                        dist2 = dtw(template_mfccs[1], curr_mfcc)
                        print(f"DTW comp. to template #1: {dist1:.3f}")
                        print(f"DTW comp. to template #2: {dist2:.3f}")
                        min_dist = min(dist1, dist2)
                        if min_dist <= dtw_threshold:
                            word_id = 0 if dist1 <= dist2 else 1
                            print(f"Word {word_id + 1} was said")
                        else:
                            print("DTW reject: unknown word")
                    else:
                        print("No templates loaded")

                    if word_id != -1:
                        control_q.put((word_id, float(avg_score)))

                    ########################################################
                    words_q.put(word)
            elif len(word_frames) > 0:
                print("not a word")
                word_frames = []


def start():
    with sddev.InputStream(samplerate = fs, blocksize = f_samples, channels = channel, callback = callback, dtype='int16'): #dtype added for silero, 15.12
        print("ctrl c to exit")
        input("Please record the commands\n")
        while True:
            try:
                word = words_q.get(timeout = 0.05)
                word = cleaning_f.cleaned(word)     #cleaned
                word = normalization_f.normalized(word)     #normalized
                #plotting.plotting(word)    #uncomment to see
                #playback.playback(word)    #uncomment to hear
            except Empty:
                continue
            except KeyboardInterrupt:
                print("exit")
                break


if __name__ == "__main__":
    start()
