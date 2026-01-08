#made by: Michał Świtalski
#imdio week three, 22.11.2025

import librosa

def normalized(y, fs = 16000):
    normalized_audio = librosa.util.normalize(y)
    return normalized_audio
