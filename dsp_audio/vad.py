#made by: Michał Świtalski
#imdio week three, 22.11.2025

#updated on 06.01.2026

import torch
import numpy


model, utils = torch.hub.load(repo_or_dir='snakers4/silero-vad',
                              model='silero_vad',
                              force_reload=False,
                              trust_repo=True)
model.reset_states()

def _int2float(sound):
    # Int16 to Float32
    if sound.dtype == numpy.float32:
        return sound
    abs_max = numpy.abs(sound).max()
    sound = sound.astype('float32')
    if abs_max > 0:
        sound *= 1/32768 #2^15, last one for sign
    return sound

def vad(frame):
    # convert to Float32
    audio_float32 = _int2float(frame)

    audio_tensor = torch.from_numpy(audio_float32)
    if len(audio_tensor.shape) == 1:
        audio_tensor = audio_tensor.unsqueeze(0)

    speech_prob = model(audio_tensor, 16000).item()

    return speech_prob > 0.5