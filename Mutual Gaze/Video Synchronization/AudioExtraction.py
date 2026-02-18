import os
from moviepy.video.io.VideoFileClip import VideoFileClip

# Get the directory of the current script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Assume the project root is one level up from the Scripts directory
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

def extraction(path):
    all_entries = os.listdir(path)
    video_filenames = [f for f in all_entries if os.path.isfile(os.path.join(path, f))]
    
    # Audio extraction function
    def extract_audio(video_path):
        video_clip = VideoFileClip(video_path)
        audio_clip = video_clip.audio
        return audio_clip
    
    audio_files = []
    # Construct output directory path relative to the project root
    output_audio_dir = os.path.join(PROJECT_ROOT, "Audio")

    os.makedirs(output_audio_dir, exist_ok=True) # Create dir if not exists, including parents

    for video_filename in video_filenames:
        # Construct the full path to the video file
        full_video_path = os.path.join(path, video_filename)
        audio_clip1 = extract_audio(full_video_path)
        base_name, _ = os.path.splitext(video_filename)
        output_mp3_filename = base_name + '.mp3'
        full_output_mp3_path = os.path.join(output_audio_dir, output_mp3_filename)
        # Write the audio clip to the output path
        audio_clip1.write_audiofile(full_output_mp3_path)
        audio_files.append(full_output_mp3_path) # Append the full path


    return audio_files, video_filenames

