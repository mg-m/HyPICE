import numpy as np
import matplotlib
import matplotlib.pyplot as plt

import librosa

def audio_offset(baby, mom):
    x_1, fs = librosa.load(baby)
    x_2, fs = librosa.load(mom)
    
    fig, ax = plt.subplots(nrows=2, sharex=True, sharey=True)
    librosa.display.waveshow(x_1, sr=fs, ax=ax[0])
    ax[0].set(title='Baby Version $X_1$')
    ax[0].label_outer()
    
    librosa.display.waveshow(x_2, sr=fs, ax=ax[1])
    ax[1].set(title='Mam Version $X_2$')
    
    hop_length = 1024
    
    x_1_chroma = librosa.feature.chroma_cqt(y=x_1, sr=fs,
                                             hop_length=hop_length)
    x_2_chroma = librosa.feature.chroma_cqt(y=x_2, sr=fs,
                                             hop_length=hop_length)
    
    D, wp = librosa.sequence.dtw(X=x_1_chroma, Y=x_2_chroma, metric='cosine')
    wp_s = librosa.frames_to_time(wp, sr=fs, hop_length=hop_length)
    
    deltas = wp_s[:, 1] - wp_s[:, 0]
    mean_offset = np.mean(deltas)
    median_offset = np.median(deltas)
    
    return median_offset