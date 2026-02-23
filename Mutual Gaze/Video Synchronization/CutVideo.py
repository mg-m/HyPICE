from moviepy import VideoFileClip


def cut_video_segment(video_path: str, start_time: float, end_time: float) -> VideoFileClip | None:
    video_clip = VideoFileClip(video_path)
    if start_time < 0:
        start_time = 0
    if end_time > video_clip.duration:
        end_time = video_clip.duration
    if start_time >= end_time:
        print(f"Warning: start_time ({start_time}) >= end_time ({end_time}). Returning None.")
        video_clip.close()
        return None

    segment_clip = video_clip.subclipped(start_time, end_time)
    return segment_clip

    