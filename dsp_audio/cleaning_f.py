#made by: Michał Świtalski
#imdio week three, 22.11.2025

import noisereduce as noisered

def cleaned(y, fs = 16000):
    cleaned_audio = noisered.reduce_noise(y = y, sr = fs)
    return cleaned_audio
