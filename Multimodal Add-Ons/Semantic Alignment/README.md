# SEMANTIC ALIGNMENT

Based on https://github.com/ppsp-team/PsychoSync 

Adapted from [ALIGN](https://github.com/nickduran/align-linguistic-alignment) by Duran, N., Paxton, A., & Fusaroli, R. (2019).

## Notes

The line `tempC2C.append(xT2T)` in the original file [`calculate_alignment.py`](https://github.com/nickduran/align-linguistic-alignment/blob/2b3928caf2e562dddfdf9c029879d8933cc59f7d/src/align/calculate_alignment.py#L904C28-L904C32) should be replace by `tempC2C.append(xC2C)`.

## Installation

Get [uv](https://docs.astral.sh/uv/) and then, in the cloned repository, run:

```bash
uv sync
```

Also, do not forget to run once this:
```bash
uv run ipython
```

And then:
```python
import nltk
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
nltk.download('averaged_perceptron_tagger_eng')
```

You will also need to download [GoogleNews-vectors-negative300.bin.gz](https://drive.google.com/file/d/0B7XkCwpI5KDYNlNUTTlSS21pQmM/edit?resourcekey=0-wjGZdNAUop6WykTtMip30g).

Finally, you need to setup all the paths properly in `config.py`.

## Execution

```bash
uv run main.py
```
