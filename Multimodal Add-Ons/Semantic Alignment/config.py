# copy and rename this file to config.py
# and set the data_folder variable to your data folder path
import os
current_dir=os.getcwd()
print(f"Current directory: {current_dir}")
data_folder = os.path.join(current_dir, "Desktop","semantic_alignment","rawdata")
semantic_model_path = os.path.join(current_dir, "Desktop","semantic_alignment","align_concatenated_dataframe.txt")
google_news_path = os.path.join(current_dir, "Desktop","semantic_alignment","GoogleNews-vectors-negative300.bin")