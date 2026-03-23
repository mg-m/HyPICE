import numpy as np
import librosa

def audio_offset(file1, file2):
    # On définit une fréquence cible fixe pour l'analyse (8kHz est idéal pour la voix/sync)
    target_sr = 8000 
    
    # On charge explicitement avec sr=target_sr pour forcer la cohérence dès le chargement
    # Librosa gérera le rééchantillonnage proprement pour les deux fichiers.
    try:
        y1, sr1 = librosa.load(file1, sr=target_sr)
        y2, sr2 = librosa.load(file2, sr=target_sr)
    except Exception as e:
        print(f"Erreur lors du chargement des fichiers audio : {e}")
        return 0.0

    # Paramètres de fenêtrage
    # Un hop_length plus petit (ex: 512 ou 1024) augmenterait la précision, 
    # mais 2048 est un bon compromis vitesse/précision pour de longues vidéos.
    hop_len = 2048 
    
    # Extraction des MFCCs
    # On s'assure que le sr passé aux MFCC est bien celui utilisé au chargement
    x1 = librosa.feature.mfcc(y=y1, sr=target_sr, n_mfcc=13, hop_length=hop_len)
    x2 = librosa.feature.mfcc(y=y2, sr=target_sr, n_mfcc=13, hop_length=hop_len)

    # Calcul du Dynamic Time Warping (DTW)
    # Le DTW trouve le chemin optimal d'alignement entre les deux séquences
    D, wp = librosa.sequence.dtw(X=x1, Y=x2, metric='euclidean')

    # Calcul de l'offset
    # wp est le chemin de correspondance (warping path)
    # On l'inverse pour partir du début de l'enregistrement
    best_path = wp[::-1]
    
    # Calcul de la différence de frames au point de départ de l'alignement
    # frame_diff = (index frame fichier 1) - (index frame fichier 2)
    frame_diff = best_path[0][0] - best_path[0][1]
    
    # Conversion des frames en secondes
    # Formule : décalage_frames * (taille_du_pas / fréquence_échantillonnage)
    offset_seconds = frame_diff * (hop_len / target_sr)
    
    return offset_seconds