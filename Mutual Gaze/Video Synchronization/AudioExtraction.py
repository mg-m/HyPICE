import os
import logging
from moviepy.video.io.VideoFileClip import VideoFileClip

# Configuration du logging pour suivre les erreurs sans arrêter le script
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

# Get the directory of the current script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Assume the project root is one level up from the Scripts directory
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

VIDEO_EXTS = {'.mp4', '.avi', '.mov', '.mkv', '.wmv'}

def extraction(path):
    all_entries = os.listdir(path)
    potential_filenames = sorted(
        f for f in all_entries
        if os.path.isfile(os.path.join(path, f))
        and os.path.splitext(f)[1].lower() in VIDEO_EXTS
    )

    audio_files = []
    successful_video_filenames = []
    
    # Construct output directory path relative to the project root
    output_audio_dir = os.path.join(PROJECT_ROOT, "Audio")
    os.makedirs(output_audio_dir, exist_ok=True)

    for video_filename in potential_filenames:
        full_video_path = os.path.join(path, video_filename)
        video_clip = None
        
        # --- CORRECTION M13 : Gestion des erreurs de lecture et d'écriture ---
        try:
            print(f"Extraction audio de : {video_filename}...")
            video_clip = VideoFileClip(full_video_path)
            
            if video_clip.audio is None:
                logging.warning(f"La vidéo {video_filename} ne contient pas de piste audio.")
                continue

            audio_clip = video_clip.audio
            base_name, _ = os.path.splitext(video_filename)
            full_output_mp3_path = os.path.join(output_audio_dir, base_name + '.mp3')
            
            # Extraction effective
            audio_clip.write_audiofile(full_output_mp3_path, logger=None) # logger=None évite de polluer la console
            
            audio_files.append(full_output_mp3_path)
            successful_video_filenames.append(video_filename)
            
        except Exception as e:
            logging.error(f"Impossible de traiter {video_filename}. Erreur : {str(e)}")
            
        finally:
            # On s'assure de libérer le fichier même en cas d'erreur
            if video_clip is not None:
                video_clip.close()

    return audio_files, successful_video_filenames

