#made by: Michał Świtalski
#imdio week eight, 06,01,2026

import rms

def get_game_score(audio_data, min_threshold, max_threshold):
    current_rms = rms.calculate_rms(audio_data)
    score = (current_rms - min_threshold) / (max_threshold - min_threshold) #normalization
    return int(score * 100)