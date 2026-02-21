import numpy as np

import librosa


def audio_offset(baby: str, mom: str) -> float:
    x_1, fs = librosa.load(baby)
    x_2, fs = librosa.load(mom)

    hop_length = 1024

    x_1_chroma = librosa.feature.chroma_cqt(y=x_1, sr=fs,
                                             hop_length=hop_length)
    x_2_chroma = librosa.feature.chroma_cqt(y=x_2, sr=fs,
                                             hop_length=hop_length)

    D, wp = librosa.sequence.dtw(X=x_1_chroma, Y=x_2_chroma, metric='cosine')
    wp_s = librosa.frames_to_time(wp, sr=fs, hop_length=hop_length)

    deltas = wp_s[:, 1] - wp_s[:, 0]
    median_offset = np.median(deltas)

    return median_offset