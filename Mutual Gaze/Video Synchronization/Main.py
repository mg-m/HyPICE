import os
import sys
# Ajout de multiprocessing pour la gestion intelligente des ressources
import multiprocessing 

from moviepy import VideoFileClip, clips_array

from AudioExtraction import extraction
from AudioSync import audio_offset
from CutVideo import cut_video_segment

# --- CONFIGURATION DES RESSOURCES (Fix M12) ---
# On récupère le nombre de cœurs logiques disponibles
# On en garde généralement 1 de libre pour le système, avec un minimum de 1
NUM_THREADS = max(1, os.cpu_count() or 1)
print(f"Système détecté : Utilisation de {NUM_THREADS} threads pour l'encodage vidéo.")

# Configuration des dossiers
video_input_dir = r"C:\Users\367540\Desktop\gaze_detection\Video_sync\Raw_Data_to_sync"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
output_data_dir = os.path.join(PROJECT_ROOT, "OutputDataSynced")
os.makedirs(output_data_dir, exist_ok=True) 

# Extraction Audio
print("Audio extraction from videos...")
audio_files, video_filenames = extraction(video_input_dir)

if len(audio_files) < 2:
    print("Error: Need at least 2 video files.")
    sys.exit(1)

full_video_paths = [os.path.join(video_input_dir, f) for f in video_filenames]

# Calcul de l'offset
print("\nAudio offset calculation...")
median_offset = audio_offset(audio_files[0], audio_files[1])

# Détermination des points de coupe
with VideoFileClip(full_video_paths[0]) as clip1_tmp:
    duration1 = clip1_tmp.duration
with VideoFileClip(full_video_paths[1]) as clip2_tmp:
    duration2 = clip2_tmp.duration

start_time_clip1 = 0.0
start_time_clip2 = 0.0

if median_offset > 0:
    start_time_clip2 = median_offset
else:
    start_time_clip1 = abs(median_offset)

common_end_offset = min(duration1 - start_time_clip1, duration2 - start_time_clip2)
end_time_clip1 = start_time_clip1 + common_end_offset
end_time_clip2 = start_time_clip2 + common_end_offset

# Découpe
print("Cutting video segments...")
cut_clip1 = cut_video_segment(full_video_paths[0], start_time_clip1, end_time_clip1)
cut_clip2 = cut_video_segment(full_video_paths[1], start_time_clip2, end_time_clip2)

if cut_clip1 is None or cut_clip2 is None:
    print("Error during video clip cutting.")
    sys.exit(1)

# Sauvegarde des clips individuels (Fix M12 appliqué ici)
output_cut_clip1_path = os.path.join(output_data_dir, f"synced_{os.path.splitext(video_filenames[0])[0]}.mp4")
output_cut_clip2_path = os.path.join(output_data_dir, f"synced_{os.path.splitext(video_filenames[1])[0]}.mp4")

cut_clip1.write_videofile(output_cut_clip1_path, threads=NUM_THREADS, codec="libx264", audio_codec="aac", preset='ultrafast')
cut_clip2.write_videofile(output_cut_clip2_path, threads=NUM_THREADS, codec="libx264", audio_codec="aac", preset='ultrafast')

# Combinaison côte à côte
target_height = min(cut_clip1.h, cut_clip2.h)

if cut_clip1.h != target_height:
    cut_clip1 = cut_clip1.resized(height=target_height)
if cut_clip2.h != target_height:
    cut_clip2 = cut_clip2.resized(height=target_height)

final_clip = clips_array([[cut_clip1, cut_clip2]])
output_combined_filepath = os.path.join(output_data_dir, '003_AP_synchronized_combined_video.mp4')

# Sauvegarde finale (Fix M12 appliqué ici)
final_clip.write_videofile(output_combined_filepath, threads=NUM_THREADS, codec="libx264", audio_codec="aac", preset='ultrafast')

print("\nProcess completed successfully!")

# Libération des ressources
cut_clip1.close()
cut_clip2.close()
final_clip.close()
