from AudioExtraction import extraction
from AudioSync import audio_offset
from CutVideo import cut_video_segment 
import os 
from moviepy import VideoFileClip, clips_array, CompositeVideoClip

# Configuration 
video_input_dir = 'C:\\Users\\367540\\Desktop\\gaze_detection\\Video_sync\\Raw_Data_to_sync\\'
# Get the directory of the current script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Assume the project root is one level up from the Scripts directory
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
output_data_dir = os.path.join(PROJECT_ROOT, "OutputDataSynced")
os.makedirs(output_data_dir, exist_ok=True) 

# Audio extraction
print("Audio extraction from videos...")
audio_files, video_filenames = extraction(video_input_dir)
print(f"Audio : {audio_files}")
print(f"Videos : {video_filenames}")

if len(audio_files) < 2:
    print("Warning: Less than 2 audio files were extracted. Please check the input directory and ensure it contains at least 2 video files.")
    exit()

full_video_paths = [os.path.join(video_input_dir, f) for f in video_filenames]

# Audio offset calculation
print("\n Audio offset calculation between the two videos...")
median_offset = audio_offset(audio_files[0], audio_files[1])
print(f"Offset : {median_offset:.2f} seconds")

# Cut videos for synchronization and align the ends
print("\n Cutting videos for synchronization and aligning the ends...")

clip1_original = VideoFileClip(full_video_paths[0])
clip2_original = VideoFileClip(full_video_paths[1])

duration1 = clip1_original.duration
duration2 = clip2_original.duration

start_time_clip1 = 0.0
start_time_clip2 = 0.0

if median_offset > 0:
    start_time_clip2 = median_offset
    print(f"Video '{video_filenames[1]}' will start at {start_time_clip2:.2f}s.")
else:
    start_time_clip1 = abs(median_offset)
    print(f"Video '{video_filenames[0]}' will start at {start_time_clip1:.2f}s.")

# Effective durations after applying the start offsets
effective_duration_clip1 = duration1 - start_time_clip1
effective_duration_clip2 = duration2 - start_time_clip2

# Common end offset to ensure both clips end at the same time
common_end_offset = min(effective_duration_clip1, effective_duration_clip2)

# End times for cutting the clips
end_time_clip1 = start_time_clip1 + common_end_offset
end_time_clip2 = start_time_clip2 + common_end_offset

print(f"Common length : {common_end_offset:.2f} seconds")
print(f"Video '{video_filenames[0]}' will be cut from {start_time_clip1:.2f}s to {end_time_clip1:.2f}s.")
print(f"Video '{video_filenames[1]}' will be cut from {start_time_clip2:.2f}s to {end_time_clip2:.2f}s.")

# Cut the video segments based on the calculated start and end times
print("First video cutting...")
cut_clip1 = cut_video_segment(full_video_paths[0], start_time_clip1, end_time_clip1)
print("Second video cutting...")
cut_clip2 = cut_video_segment(full_video_paths[1], start_time_clip2, end_time_clip2)

if cut_clip1 is None or cut_clip2 is None:
    print("Error during video clip cutting. Synchronization cannot continue.")
    exit()

# Save the individually synchronized clips before combining them
print("\n Saving the individually synchronized clips...")
output_cut_clip1_path = os.path.join(output_data_dir, f"synced_{os.path.splitext(video_filenames[0])[0]}.mp4")
output_cut_clip2_path = os.path.join(output_data_dir, f"synced_{os.path.splitext(video_filenames[1])[0]}.mp4")

print(f"Saving the first synchronized video to: {output_cut_clip1_path}")
cut_clip1.write_videofile(output_cut_clip1_path, threads=16, codec="libx264", audio_codec="aac", preset='ultrafast')
print(f"Saving the second synchronized video to: {output_cut_clip2_path}")
cut_clip2.write_videofile(output_cut_clip2_path, threads=16, codec="libx264", audio_codec="aac", preset='ultrafast')
 

# Combine the synchronized clips side by side
print("\nStep 4: Combining the synchronized videos side by side...")

# Height target for resizing to ensure both clips have the same height for side-by-side display
target_height = min(cut_clip1.h, cut_clip2.h)

# Helper to resize clips if their heights differ
if cut_clip1.h != target_height:
    print(f"Resizing first video from {cut_clip1.h} to {target_height} pixels height.")
    cut_clip1 = cut_clip1.resized(height=target_height)
if cut_clip2.h != target_height:
    print(f"Resizing second video from {cut_clip2.h} to {target_height} pixels height.")
    cut_clip2 = cut_clip2.resized(height=target_height)

final_clip = clips_array([[cut_clip1, cut_clip2]])
print("The videos have been combined side by side.")

output_combined_filepath = os.path.join(output_data_dir, 'synchronized_combined_video33.mp4')
print(f"Writing the synchronized combined video to: {output_combined_filepath}")
final_clip.write_videofile(output_combined_filepath, threads=16, codec="libx264", audio_codec="aac", preset='ultrafast')

print("\nSynchronization and combination process completed successfully !")

# Close all video clips to release resources
clip1_original.close()
clip2_original.close()
cut_clip1.close()
cut_clip2.close()
final_clip.close()





