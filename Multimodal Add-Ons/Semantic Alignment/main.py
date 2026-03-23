import os
import json
import numpy as np
import pandas as pd
import nltk
from config import data_folder, semantic_model_path, google_news_path
from prepare_transcripts import prepare_transcripts
from calculate_alignment import calculate_alignment

def ensure_nltk_resources():
    """Vérifie et télécharge les ressources NLTK seulement si nécessaire."""
    resources = {
        'tokenizers/punkt': 'punkt',
        'corpora/wordnet': 'wordnet',
        'taggers/averaged_perceptron_tagger': 'averaged_perceptron_tagger',
        'taggers/averaged_perceptron_tagger_eng': 'averaged_perceptron_tagger_eng'
    }
    
    for path, package in resources.items():
        try:
            nltk.data.find(path)
        except LookupError:
            print(f"Resource {package} not found. Downloading...")
            nltk.download(package, quiet=True)

def main():
    # S'assurer que les ressources sont présentes avant de commencer
    ensure_nltk_resources()

    files = os.listdir(data_folder)
    json_files = sorted([f for f in files if f.endswith('.json')])
    print(f"Found {len(json_files)} JSON files in the data folder: {data_folder}\n")

    for json_file in json_files:
        # load the JSON file and process it
        with open(os.path.join(data_folder, json_file), 'r') as f:
            data = json.load(f)
            print(f"# {json_file} with {len(data)} entries.\n")

        # Check the speakers utterances to identify them
        unique_speakers = np.unique([d.get('speaker', d.get('participant')) 
                                   for d in data if d.get('speaker') or d.get('participant')])
        
        for speaker in unique_speakers:
            print(f"## Speaker: {speaker}")
            utterances = [d['text'] for d in data if d.get('speaker', d.get('participant')) == speaker]
            print('\n'.join(['- ' + text for text in utterances[:10]]))
            print(f"> Number of utterances for {speaker}: {len(utterances)}\n")

        # --- Normalize key names ---
        for d in data:
            if 'participant' in d and 'speaker' not in d:
                d['speaker'] = d['participant']

        # --- Create DataFrame ---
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

        # --- Map numeric labels to names ---
        mapping = speakers.query(f"json_file == '{json_file[:-5]}'")
        if mapping.empty:
            raise ValueError(f"No speaker mapping found for {json_file[:-5]} in speakers.csv")

        participant_mapping = {}
        if "speaker_1" in mapping.columns and "speaker_2" in mapping.columns:
            participant_mapping = {
                '1': str(mapping["speaker_1"].values[0]),
                '2': str(mapping["speaker_2"].values[0]),
            }

        # --- Replace labels and concatenate ---
        df['participant'] = df['participant'].astype(str).replace(participant_mapping)
        df['group'] = (df['participant'] != df['participant'].shift()).cumsum()

        df_concatenated = (
            df.groupby(['group', 'participant'])
              .agg({
                  'content': lambda x: ' '.join(x),
                  'lemma': lambda x: ' '.join(x) if x.iloc[0] else ''
              })
              .reset_index()
        )

        df_concatenated = df_concatenated[['participant', 'content', 'lemma']]

        # --- Save and Prepare ---
        output_file = os.path.join(data_folder, json_file.replace('.json', '_processed.txt'))
        df_concatenated.to_csv(output_file, sep='\t', index=False)
        print(f"Processed transcript saved to: {output_file}")

        print("\n--- Preparing transcripts for alignment ---")
        df_prepped = prepare_transcripts(
            input_files=output_file,
            output_file_directory=data_folder,
            input_as_directory=False
        )
        df_prepped.to_csv(output_file, sep='\t', index=False)

        # --- Compute alignment ---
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
        print(f"Semantic alignment completed for {json_file}.\n")

if __name__ == "__main__":
    main()