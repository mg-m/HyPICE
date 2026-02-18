import os

from moviepy import VideoFileClip

# Get the directory of the current script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Assume the project root is one level up from the Scripts directory
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

def cut_video(video2cut, offset):
    # Cut the video from the offset to the end and save it to the OutputData folder
    video_clip = VideoFileClip(video2cut)
    recut_video = video_clip.subclip(offset) 
    
    video_basename = os.path.basename(video2cut)

    output_data_dir = os.path.join(PROJECT_ROOT, "OutputData")
    
    os.makedirs(output_data_dir, exist_ok=True) 
    
    output_filepath = os.path.join(output_data_dir, 'cut_from_offset_' + video_basename)
    recut_video.write_videofile(output_filepath, threads=4, codec="libx264", audio_codec="aac")
    
    return output_filepath

def cut_video_segment(video_path, start_time, end_time):
    # Cut a segment of the video from start_time to end_time and return the segment as a VideoFileClip object
    video_clip = VideoFileClip(video_path)
    if start_time < 0:
        start_time = 0
    if end_time > video_clip.duration:
        end_time = video_clip.duration
    if start_time >= end_time:
        print(f"Warning: The start time ({start_time}) is greater than or equal to the end time ({end_time}). Returning an empty clip.")
        return None 
        
    segment_clip = video_clip.subclipped(start_time, end_time)
    return segment_clip

    