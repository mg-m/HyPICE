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
    ensure_nltk_resources()

    # Récupération des fichiers
    files = os.listdir(data_folder)
    json_files = sorted([f for f in files if f.endswith('.json')])
    
    if not json_files:
        print(f"No JSON files found in {data_folder}")
        return

    # On ne prend que le premier fichier pour le moment (Traitement unique)
    json_file = json_files[0]
    print(f"Processing single file: {json_file}\n")

    # 1. Chargement des données
    with open(os.path.join(data_folder, json_file), 'r') as f:
        data = json.load(f)
    
    # --- Normalize key names ---
    for d in data:
        if 'participant' in d and 'speaker' not in d:
            d['speaker'] = d['participant']

    # 2. Identification des speakers (Aperçu)
    unique_speakers = np.unique([d.get('speaker') for d in data if d.get('speaker')])
    for speaker in unique_speakers:
        utterances = [d['text'] for d in data if d.get('speaker') == speaker]
        print(f"## Speaker: {speaker} ({len(utterances)} utterances)")

    # 3. Création du DataFrame
    df = pd.DataFrame({
        'participant': [d.get('speaker') for d in data],
        'content': [d.get('text', '') for d in data],
        'lemma': [''] * len(data)
    })

    # 4. Mapping des speakers via CSV
    speakers_path = os.path.join(data_folder, 'speakers.csv')
    if not os.path.exists(speakers_path):
        raise FileNotFoundError(f"Missing mapping file: {speakers_path}")

    speakers_df = pd.read_csv(speakers_path)
    file_id = json_file[:-5] # Enlever .json
    mapping_row = speakers_df.query(f"json_file == '{file_id}'")

    if mapping_row.empty:
        raise ValueError(f"No mapping found for {file_id} in speakers.csv")

    participant_mapping = {
        '1': str(mapping_row["speaker_1"].values[0]),
        '2': str(mapping_row["speaker_2"].values[0]),
    }

    # 5. Transformation et Concatenation
    df['participant'] = df['participant'].astype(str).replace(participant_mapping)
    df['group'] = (df['participant'] != df['participant'].shift()).cumsum()

    df_concatenated = (
        df.groupby(['group', 'participant'])
          .agg({
              'content': lambda x: ' '.join(x),
              'lemma': lambda x: '' # Sera rempli par prepare_transcripts
          })
          .reset_index()[['participant', 'content', 'lemma']]
    )

    # 6. Sauvegarde et Alignement
    output_file = os.path.join(data_folder, json_file.replace('.json', '_processed.txt'))
    df_concatenated.to_csv(output_file, sep='\t', index=False)
    
    print("\n--- Running Prepare Transcripts ---")
    df_prepped = prepare_transcripts(
        input_files=output_file,
        output_file_directory=data_folder,
        input_as_directory=False
    )
    # On resauvegarde le fichier enrichi par prepare_transcripts
    df_prepped.to_csv(output_file, sep='\t', index=False)

    print("\n--- Computing Semantic Alignment ---")
    calculate_alignment(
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
    
    print(f"\nSuccess: Alignment completed for {json_file}")

if __name__ == "__main__":
    main()