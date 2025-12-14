#made by: Michał Świtalski
#imdio week six, 14.12.2025

import librosa
import numpy


def extract_mfcc(word, fs=16000, n_mfcc=13): # 13 mfcc's chosen

    mfcc = librosa.feature.mfcc(
        y=word,
        sr=fs,
        n_mfcc=n_mfcc
    )

    return mfcc.T   # transpose, so shows time first
