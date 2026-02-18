[![Made with Python](https://img.shields.io/badge/Made%20with-Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)

![Last Commit](https://img.shields.io/github/last-commit/USERNAME/REPO)


# Video Synchronisation Pipeline (Audio-Based)

This repository provides a Python-based pipeline for synchronising two video files by analysing their audio tracks and generating a side-by-side composite video.

---

## Overview

The system uses Dynamic Time Warping (DTW) on audio features to find the exact time offset between two recordings of the same event.  
Once the offset is calculated, it trims the videos so they start and end at the same moment, then renders them into a single dual-view MP4.

---

## File Structure 

### 1 Main.py  
- Sets up the directory structure  
- Calls the extraction and sync modules  
- Computes the start/end points based on the audio offset  
- Handles final video rendering and resizing  

### 2 AudioExtraction.py  
- Uses `moviepy` to isolate audio streams  
- Saves audio as `.mp3` files in the `/Audio` directory  

### 3 AudioSync.py  
-  Uses `librosa.sequence.dtw` to align the two audio signals  
- Computes the median time difference across the alignment path to estimate how many seconds one video lags behind the other  

### 4 CutVideo.py  
- Trims clips (`subclip`) based on calculated start/end times  
- Includes safety checks (e.g., prevents trimming past video duration)

---

## Getting Started

### Prerequisites

- Python 3.13.2  
- moviepy  
- librosa  
- numpy  
- matplotlib  

### Usage

- Place your two raw video files in the directory specified in Main.py (default: Raw_Data_to_sync/)
- Run the main script: python Main.py
- Find your synchronised clips and the final combined video in: OutputDataSynced/
