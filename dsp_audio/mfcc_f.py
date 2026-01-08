#made by: Michał Świtalski
#imdio week six, 14.12.2025

#updated 8.01.2026

import librosa
import numpy


def extract_mfcc(word, fs=16000, n_mfcc=13): # 13 mfcc's chosen
    #####
    word = numpy.asarray(word)
    if word.dtype != numpy.float32 and word.dtype != numpy.float64:
        word = word.astype(numpy.float32) / 32768.0
    else:
        word = word.astype(numpy.float32)
    #####
    mfcc = librosa.feature.mfcc(
        y=word,
        sr=fs,
        n_mfcc=n_mfcc
    )

    return mfcc.T   # transpose, so shows time first
