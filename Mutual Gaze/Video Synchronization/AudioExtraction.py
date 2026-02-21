import os
from moviepy.video.io.VideoFileClip import VideoFileClip

# Get the directory of the current script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Assume the project root is one level up from the Scripts directory
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

VIDEO_EXTS = {'.mp4', '.avi', '.mov', '.mkv', '.wmv'}


def extraction(path):
    all_entries = os.listdir(path)
    video_filenames = sorted(
        f for f in all_entries
        if os.path.isfile(os.path.join(path, f))
        and os.path.splitext(f)[1].lower() in VIDEO_EXTS
    )

    audio_files = []
    # Construct output directory path relative to the project root
    output_audio_dir = os.path.join(PROJECT_ROOT, "Audio")
    os.makedirs(output_audio_dir, exist_ok=True)

    for video_filename in video_filenames:
        full_video_path = os.path.join(path, video_filename)
        video_clip = VideoFileClip(full_video_path)
        audio_clip = video_clip.audio
        base_name, _ = os.path.splitext(video_filename)
        full_output_mp3_path = os.path.join(output_audio_dir, base_name + '.mp3')
        audio_clip.write_audiofile(full_output_mp3_path)
        video_clip.close()
        audio_files.append(full_output_mp3_path)

    return audio_files, video_filenames

