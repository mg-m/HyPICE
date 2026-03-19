# HyPICE – An Integrated Open-Source Pipeline for Developmental EEG Hyperscanning

[![Made withJupyter](https://img.shields.io/badge/Made%20with-Jupyter-orange?style=for-the-badge&logo=Jupyter)](https://jupyter.org/try)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://GitHub.com/Naereen/StrapDown.js/graphs/commit-activity)

HyPICE is an open-source, end-to-end pipeline for **adult–infant EEG hyperscanning** in naturalistic social interaction contexts.  
It integrates **developmentally adaptive EEG preprocessing** with **inter-brain connectivity analysis** and **behavioural event detection**, providing a unified and reproducible workflow for studying neural synchronisation during early social interaction.

---

HyPICE (Hyperscanning Pipeline for Infant–Caregiver EEG) integrates two open-source libraries into a unified workflow:

- **APICE-Py**  
  Data-driven artefact handling and adaptive preprocessing for developmental EEG.

- **HyPyP**  
  Inter-brain connectivity and synchronisation analysis for hyperscanning data.

---

## Behaviourally Informed Hyperscanning

To improve the interpretability of neural synchrony in **naturalistic interactions**, HyPICE integrates an automated **mutual gaze detection** from synchronised video recordings.

---

## Repository Structure 

```text
HyPICE/
├── README.md
├── figures/
    ├── workflow.png
    └── abstract.png
├── Mutual_Gaze/
    ├── Classifier/
        ├── README.md
        ├── mutual_gaze_classifier_multi.pkl
        ├── mutual_gaze_detection.ipynb
        └── figures/
            ├── mutual_gaze_explainer.mp4
            ├── roc_curve_lockbox.png
            └── roc_curve_cross.png
    └── Video_Synchronisation/
        ├── README.md
        ├── Main.py
        ├── AudioExtraction.py
        ├── AudioSync.py
        └── CutVideo.py
├── Hyperscanning_Preprocessing/
    ├── README.md
    ├── step0.1_rename_files.ipynb
    ├── step0.2_preprocessing.ipynb
    ├── main_config.py
    ├── step0.4_preprocessing.ipynb
    ├── frequency_band_detection.ipynb
    ├── step0.5_data_analysis.ipynb
    ├── apice/
    ├── data_demo/
        ├── adult_raw.fif
        └── infant_raw.fif
    └── utils/
        ├── environment.yml
└── Multimodal Add-Ons/
    ├── Cardiac Syncrhony/
        └── ecg_analysis.ipynb
    └── Semantic Alignment/
        ├── README.md
        ├── gutenberg.txt
        ├── main.py
        ├── prepare_transcripts.py
        ├── config.py
        ├── analysis.ipynb
        └── calculate_alignment.py


