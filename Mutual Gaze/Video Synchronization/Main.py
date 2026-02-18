# -*- coding: utf-8 -*-
"""
Created on Thu Dec  5 11:03:16 2024

@author: Seb
"""

from AudioExtraction import extraction
from AudioSync import audio_offset
from CutVideo import cut_video_segment # Importe la nouvelle fonction de découpe de segment
import os 
from moviepy import VideoFileClip, clips_array, CompositeVideoClip

# --- Configuration des chemins ---
# Remplacez ce chemin par le répertoire contenant vos vidéos brutes
video_input_dir = 'C:\\Users\\367540\\Desktop\\gaze_detection\\Video_sync\\Raw_Data_to_sync\\'

# Construire le chemin du répertoire de sortie par rapport à la racine du projet
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
output_data_dir = os.path.join(PROJECT_ROOT, "OutputDataSynced")
os.makedirs(output_data_dir, exist_ok=True) # Créer le répertoire s'il n'existe pas

# --- Étape 1 : Extraction des pistes audio ---
print("Étape 1 : Extraction des pistes audio...")
audio_files, video_filenames = extraction(video_input_dir)
print(f"Fichiers audio extraits : {audio_files}")
print(f"Fichiers vidéo originaux : {video_filenames}")

if len(audio_files) < 2:
    print("Erreur : Moins de deux fichiers audio trouvés pour la synchronisation.")
    exit()

# Assurez-vous que les chemins complets des vidéos sont disponibles
full_video_paths = [os.path.join(video_input_dir, f) for f in video_filenames]

# --- Étape 2 : Calcul du décalage audio ---
print("\nÉtape 2 : Calcul du décalage audio entre les deux premières vidéos...")
# audio_files[0] est la première vidéo, audio_files[1] est la seconde
median_offset = audio_offset(audio_files[0], audio_files[1])
print(f"Décalage médian trouvé : {median_offset:.2f} secondes")

# --- Étape 3 : Découpage et synchronisation des vidéos ---
print("\nÉtape 3 : Découpage des vidéos pour la synchronisation et l'alignement des fins...")

# Charger les clips vidéo originaux pour obtenir leurs durées
clip1_original = VideoFileClip(full_video_paths[0])
clip2_original = VideoFileClip(full_video_paths[1])

duration1 = clip1_original.duration
duration2 = clip2_original.duration

# Calculer les temps de début synchronisés
start_time_clip1 = 0.0
start_time_clip2 = 0.0

if median_offset > 0:
    # La vidéo 2 (mom) est en retard, la vidéo 1 (baby) commence à 0
    start_time_clip2 = median_offset
    print(f"La vidéo '{video_filenames[1]}' commencera à {start_time_clip2:.2f}s.")
else:
    # La vidéo 1 (baby) est en retard ou pas de décalage, la vidéo 2 (mom) commence à 0
    start_time_clip1 = abs(median_offset)
    print(f"La vidéo '{video_filenames[0]}' commencera à {start_time_clip1:.2f}s.")

# Calculer les durées effectives restantes après le début synchronisé
effective_duration_clip1 = duration1 - start_time_clip1
effective_duration_clip2 = duration2 - start_time_clip2

# Déterminer le temps de fin commun (la plus courte des durées effectives)
common_end_offset = min(effective_duration_clip1, effective_duration_clip2)

# Calculer les temps de fin réels pour chaque clip
end_time_clip1 = start_time_clip1 + common_end_offset
end_time_clip2 = start_time_clip2 + common_end_offset

print(f"Durée commune des vidéos synchronisées : {common_end_offset:.2f} secondes")
print(f"La vidéo '{video_filenames[0]}' sera coupée de {start_time_clip1:.2f}s à {end_time_clip1:.2f}s.")
print(f"La vidéo '{video_filenames[1]}' sera coupée de {start_time_clip2:.2f}s à {end_time_clip2:.2f}s.")

# Couper les vidéos en segments synchronisés
print("Découpe de la première vidéo...")
cut_clip1 = cut_video_segment(full_video_paths[0], start_time_clip1, end_time_clip1)
print("Découpe de la deuxième vidéo...")
cut_clip2 = cut_video_segment(full_video_paths[1], start_time_clip2, end_time_clip2)

if cut_clip1 is None or cut_clip2 is None:
    print("Erreur lors de la découpe des clips vidéo. La synchronisation ne peut pas continuer.")
    exit()

# --- Étape 3.5 : Enregistrement des vidéos synchronisées et découpées ---
print("\nÉtape 3.5 : Enregistrement des vidéos synchronisées individuellement...")
output_cut_clip1_path = os.path.join(output_data_dir, f"synced_{os.path.splitext(video_filenames[0])[0]}.mp4")
output_cut_clip2_path = os.path.join(output_data_dir, f"synced_{os.path.splitext(video_filenames[1])[0]}.mp4")

print(f"Enregistrement de la première vidéo synchronisée dans : {output_cut_clip1_path}")
cut_clip1.write_videofile(output_cut_clip1_path, threads=16, codec="libx264", audio_codec="aac", preset='ultrafast')
print(f"Enregistrement de la deuxième vidéo synchronisée dans : {output_cut_clip2_path}")
cut_clip2.write_videofile(output_cut_clip2_path, threads=16, codec="libx264", audio_codec="aac", preset='ultrafast')
 

# --- Étape 4 : Combinaison des vidéos côte à côte ---
print("\nÉtape 4 : Combinaison des vidéos synchronisées côte à côte...")

# Redimensionner les clips pour qu'ils aient la même hauteur si nécessaire
# Pour l'exemple, nous allons simplement les combiner.
# Si les résolutions sont différentes, une étape de redimensionnement pourrait être nécessaire.
# Par exemple:
# if cut_clip1.h != cut_clip2.h:
#     target_height = min(cut_clip1.h, cut_clip2.h)
#     cut_clip1 = cut_clip1.resize(height=target_height)
#     cut_clip2 = cut_clip2.resize(height=target_height)

# Redimensionner les clips pour qu'ils aient la même hauteur si nécessaire
target_height = min(cut_clip1.h, cut_clip2.h)

# Ne redimensionner que si nécessaire pour éviter un traitement inutile
if cut_clip1.h != target_height:
    print(f"Redimensionnement de la première vidéo de {cut_clip1.h} à {target_height} pixels de hauteur.")
    cut_clip1 = cut_clip1.resized(height=target_height)
if cut_clip2.h != target_height:
    print(f"Redimensionnement de la deuxième vidéo de {cut_clip2.h} à {target_height} pixels de hauteur.")
    cut_clip2 = cut_clip2.resized(height=target_height)

final_clip = clips_array([[cut_clip1, cut_clip2]])
print("Les vidéos ont été combinées côte à côte.")

output_combined_filepath = os.path.join(output_data_dir, 'synchronized_combined_video33.mp4')
print(f"Écriture de la vidéo combinée synchronisée dans : {output_combined_filepath}")
final_clip.write_videofile(output_combined_filepath, threads=16, codec="libx264", audio_codec="aac", preset='ultrafast')

print("\nProcessus de synchronisation et de combinaison terminé avec succès !")

# Fermer les clips pour libérer les ressources
clip1_original.close()
clip2_original.close()
cut_clip1.close()
cut_clip2.close()
final_clip.close()





