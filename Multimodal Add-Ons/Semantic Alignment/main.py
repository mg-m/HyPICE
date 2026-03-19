import os
import json
import numpy as np
import pandas as pd
from config import data_folder, semantic_model_path, google_news_path
from prepare_transcripts import prepare_transcripts
from calculate_alignment import calculate_alignment
import nltk
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
nltk.download('averaged_perceptron_tagger_eng')

files = os.listdir(data_folder)
json_files = sorted([f for f in files if f.endswith('.json')])
print(f"Found {len(json_files)} JSON files in the data folder: {data_folder}\n")

for json_file in json_files:
    # load the JSON file and process it
    with open(os.path.join(data_folder, json_file), 'r') as f:
        data = json.load(f)
        print(f"# {json_file} with {len(data)} entries.\n")

    # Check the speakers utterances to identify them: P (patient) and T (Therapist)
    for speaker in np.unique([d.get('speaker', d.get('participant')) for d in data if d.get('speaker') or d.get('participant')]):
        print(f"## Speaker: {speaker}")
        print('\n'.join(['- ' + d['text'] 
                 for d in data 
                 if d.get('speaker', d.get('participant')) == speaker][:10]))
        print(f"> Number of utterances for {speaker}: {len([d['text'] for d in data if d.get('speaker', d.get('participant')) == speaker])}")
        print()

# --- Normalize key names to ensure compatibility ---
for d in data:
    if 'participant' in d and 'speaker' not in d:
        d['speaker'] = d['participant']

# --- Create DataFrame with standardised column names ---
df = pd.DataFrame({
    'participant': [d.get('speaker', d.get('participant')) for d in data],
    'content': [d.get('text', '') for d in data],
    'lemma': [''] * len(data)
})

# --- Load speaker mapping ---
speakers_path = os.path.join(data_folder, 'speakers.csv')
if not os.path.exists(speakers_path):
    raise FileNotFoundError(f"Expected file not found: {speakers_path}")

speakers = pd.read_csv(speakers_path)

# --- Map numeric participant labels (1,2) to names (Therapist, Patient, etc.) ---
mapping = speakers.query(f"json_file == '{json_file[:-5]}'")
if mapping.empty:
    raise ValueError(f"No speaker mapping found for {json_file[:-5]} in speakers.csv")

participant_mapping = {}
if "speaker_1" in mapping.columns and "speaker_2" in mapping.columns:
    participant_mapping = {
        '1': mapping["speaker_1"].values[0],
        '2': mapping["speaker_2"].values[0],
    }

# --- Replace participant numbers with human-readable labels ---
df['participant'] = df['participant'].astype(str).replace(participant_mapping)

# --- Concatenate successive utterances from the same participant ---
df['group'] = (df['participant'] != df['participant'].shift()).cumsum()

df_concatenated = (
    df.groupby(['group', 'participant'])
      .agg({
          'content': lambda x: ' '.join(x),
          'lemma': lambda x: ' '.join(x) if x.iloc[0] else ''
      })
      .reset_index()
)

# --- Keep only the relevant columns ---
df_concatenated = df_concatenated[['participant', 'content', 'lemma']]

# --- Save processed transcript ---
output_file = os.path.join(data_folder, json_file.replace('.json', '_processed.txt'))
df_concatenated.to_csv(output_file, sep='\t', index=False)
print(f"Processed transcript saved to: {output_file}")


# --- Prepare the transcripts for alignment ---
print("\n--- Preparing transcripts for alignment ---")
df_prepped = prepare_transcripts(
    input_files=output_file,
    output_file_directory=data_folder,
    input_as_directory=False
)
df_prepped.to_csv(output_file, sep='\t', index=False)
print(f"Prepared transcripts saved to: {output_file}")

# --- Compute semantic alignment ---
print("\n--- Computing semantic alignment ---")
[turn_df, convo_df] = calculate_alignment(
    output_file,
    maxngram=2,
    use_pretrained_vectors=True,
    semantic_model_input_file=semantic_model_path,
    pretrained_input_file=google_news_path,
    output_file_directory=data_folder,
    ignore_duplicates=True,
    high_sd_cutoff=3,
    low_n_cutoff=1,
    input_as_directory=False,
)
print("Semantic alignment completed.")
