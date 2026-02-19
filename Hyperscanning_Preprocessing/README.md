
# Hyperscanning_Preprocessing (HD EEG Adult-Infant) 

This repository contains the scripts and notebooks for the HyPICE pipeline, designed for comprehensive processing and analysis of High-Density Electroencephalography (HD EEG) data, particularly from adult-infant hyperscanning protocols. The pipeline handles data from initial renaming and preprocessing to advanced connectivity analyses.

The pipeline is structured into five main steps, each handled by a dedicated Jupyter notebook or Python script. 

The goal is to process raw data, perform artefact removal and epoching, and finally conduct a connectivity analysis to compare mother-infant dyadic synchrony between different groups.

# Repository Structure

Step 1: step0.1_rename_files.ipynb
This notebook is the initial step in the pipeline, focusing on organising and renaming raw .mff EEG files according to a standardised BIDS-like structure.

Step 2: step0.2_preprocessing.ipynb
This notebook performs the core preprocessing steps on the raw EEG data, preparing it for subsequent analysis by cleaning and removing artefacts.

Step 3: step0.3_main_config.py
This Python script integrates the APICE-Py (Automatic Preprocessing and IC Extraction) pipeline to further refine EEG data, with a focus on adaptive artefact rejection.

Step 4: step0.4_preprocessing.ipynb
This notebook focuses on epoch matching.

Frequency of Interest (FOI) Definition: frequency_band_detection.ipynb
This notebook is dedicated to detecting Frequencies of Interest (FOIs) within EEG Power Spectral Density (PSD) data.

Step 5: step0.5_data_analysis.ipynb
This notebook serves as the final analysis stage of the pipeline, utilising the HyPyP (Hyperscanning Python Pipeline) library for advanced inter-brain and intra-brain connectivity analyses and statistical comparisons.

# The Pipeline

## Step 1: Data Renaming and BIDS Conversion (step0.1_rename_files.ipynb)

This initial step prepares the raw data for the subsequent analysis. The notebook takes .mff files with a specific naming convention and renames them to a standardised format. It then organises these files into a BIDS-compliant directory structure. 

## Step 2: Preprocessing (step0.2_preprocessing.ipynb)

Data Loading and Cropping: The raw data is loaded and cropped to a specified duration.

Channel Setup: Custom montage and channel locations are applied to the data.

Artefact Removal: The pipeline uses several methods to remove noise and artefacts:

ZAPLINE: A method to remove line noise.

Targeted ICA (Independent Component Analysis): A technique to identify and remove artifacts such as heartbeats, eye movements, and muscle activity.

## Step 3: Artefact handling (main_config.py)

This script launches APICE-Py (an Automated Pipeline for Infants' Continuous EEG), performing artefact detection, removal, correction, and segmentation.

## Step 4: Epoch Matching (step0.4_preprocessing.ipynb)

Epoching and Matching: The cleaned data is then segmented into epochs (discrete time windows). The notebook finds matching epochs between the infant and mother to enable a dyadic analysis. The cleaned and matched epochs are saved for the next analysis step.

## Step 4.5: Frequency of Interest Detection (frequency_band_detection.ipynb)

This notebook is dedicated to detecting Frequencies of Interest (FOIs) within EEG Power Spectral Density (PSD) data, which can be used for the following analysis.

## Step 5: Analysis (step0.5_data_analysis.ipynb)

This final notebook focuses on the statistical analysis of the preprocessed data. Using the cleaned and matched epochs from the previous step, it performs a connectivity analysis.

# How to Run the Notebooks

Clone the Repository: Clone this repository to your local machine and install dependencies.

Create a Directory Structure: Create a folder named rawData in the same directory as the notebooks and place your .mff files inside it.

Run in Order: 

step0.1_rename_files.ipynb

step0.2_preprocessing.ipynb

main_config.py

step0.4_preprocessing.ipynb

step0.5_data_analysis.ipynb

