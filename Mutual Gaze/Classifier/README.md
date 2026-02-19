[![Made with Jupyter](https://img.shields.io/badge/Made%20with-Jupyter-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)

# Mutual Gaze Classifier 

This repository provides a pipeline for detecting mutual gaze between two subjects (e.g., an infant and a mother) in synchronised dual-view videos. It utilises `Moondream 2` for vision-language tasks and `dlib` for facial landmarking to extract precise gaze features.

---

## Overview

### 1. Feature Extraction Process
   
The classifier was obtained by processing synchronised, side-by-side video frames to extract a series of spatial and temporal features.

Step 1: Pre-processing & ROI Selection

Video Splitting: Each frame is split into two halves (left and right), typically representing the primary views of the two subjects.
Interactive ROI Definition: The user manually selects four Regions of Interest (ROIs) on the first frame:
Infant's Main Face: The infant's face in the left view.
Mother-side Target: The zone where the mother's face appears in the infant's view.
Mother's Main Face: The mother's face in the right view.
Infant-side Target: The zone where the infant's face appears in the mother's view.

Step 2: Face & Landmark Detection

Tracking: CSRT Trackers are initialised on the main face ROIs to maintain subject localisation across frames.

Moondream Face Detection: The Moondream 2 model performs secondary face detection to confirm presence within the ROIs.

Dlib Landmarks: 68-point facial landmarks are detected to identify eye centres for both subjects.

Step 3: Gaze Estimation & Feature Calculation

Gaze Projection: The model estimates gaze coordinates relative to the detected eye centres.

Gaze Targeting: The system checks if the estimated gaze point falls within the opposite subject's "Target Zone".

Distance Metrics: Euclidean distances between gaze points and the opposite subject's eye centers are calculated and normalized against the frame diagonal.

Temporal Dynamics: The system tracks gaze stability and "streaks" (consecutive frames of mutual gaze) using rolling buffers.

### 2. The Classifier
   
The classifier uses a Random Forest architecture to translate raw gaze coordinates and success flags into a behavioural "Mutual Gaze" label.

Step 1: Data Preparation & Feature Engineering

Merging: The system automatically pairs extracted feature CSVs with manual "Ground Truth" manually coded files.

Label Mapping: Textual labels ("Yes", "No", "Undetermined") are converted into numerical classes (1, 0, 2) for the model.
To provide the model with better spatial context, it calculates derived Euclidean metrics, handles missing data and uses weighted classes.

Validation: The data is split (75% Train / 25% Test) using stratification.

Output: Once the model is trained, it is saved as a .pkl file and is ready to use.

Step 2: How to Use 

Setup: Place the mutual_gaze_classifier_multi.pkl in the OUTPUT_DIR and your new video feature CSVs (from the extraction part) in the same directory.

Automatic Processing : 
The script runs an Execution Loop that looks for feature files that do not have a corresponding manual ground truth file.
It then recreates the same normalised distance features used during training to ensure consistency.
The Random Forest model processes the features and outputs a prediction (Yes/No/Undetermined).
It saves a new CSV containing the original timestamps and the generated labels.

---

# Prerequisites

- Python 3.9.23  
- torch, torchvision 
- opencv-contrib-python  
- dlib (with shape_predictor_68_face_landmarks.dat)
- transformers, Pillow, tqdm, pandas 
