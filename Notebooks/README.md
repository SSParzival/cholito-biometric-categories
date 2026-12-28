# Computational Pipeline (`Notebooks/`)

This directory contains the eight sequential Jupyter notebooks and the automated runner (`run_ipynb.py`) supporting *“Se ha perdido un cholito”: The Analogue Origins of Biometric Categories in Runaway Advertisements for Indigenous Child Servants (Lima, 1841–1869)*.

## Execution Order and Contracts

`run_ipynb.py` executes the notebooks in strict dependency order with working directory `Notebooks/` and a per-notebook timeout of 900 seconds:

| # | Notebook | Inputs | Key Outputs | Method / Fixed Parameters |
|---|---|---|---|---|
| 1 | `procesamiento_inicial.ipynb` | `data/cholitos_1.xlsx`–`cholitos_5.xlsx` | `df_avisos_cholitos.csv`, `df_fuentes.csv`, `df_fuentes_por_aviso.csv`, `valores_columnas.pdf`, `data/valores_prominentes.png`, `figures/procesamiento_inicial/*.png` | Deterministic cleaning (`object` + pandas 3 `str`), fuzzy merge (`fuzz.ratio >= 90`), ID collision & date-typo fixes, macro-mapping, binary `phi` correlation, chi-square tests. |
| 2 | `ner.ipynb` | `data/df_avisos_cholitos.csv` | `data/lemmas_individual/text_*.txt`, `data/df_avisos_cholitos-lemmatized.txt` | `spaCy` `es_core_news_md` lemmatisation, `PER`/`LOC` entities, POS frequencies, keyword contexts, bigram collocations. |
| 3 | `tf-idf.ipynb` | `data/lemmas_individual/*.txt` | `data/avisos-tfidf.pkl`, `figures/tf-idf/*.png` | `TfidfVectorizer` (Spanish stop words, `strip_accents="unicode"`), `593 × 2,859` matrix, Altair 3× exports. |
| 4 | `topic-modeling-1.ipynb` | `data/lemmas_individual/*.txt` | `data/topic-model-output/avisos_cholitos/training.txt` | Optional MALLET LDA (`NUM_TOPICS=15`); skipped automatically if `MALLET_PATH` / `mallet` is not installed. |
| 5 | `topic-modeling-2.ipynb` | `data/avisos-tfidf.pkl` | `figures/topic-modeling-2/topic_01..10_top_term_weights.png` | Exploratory `NMF(init="nndsvd", n_components=10, random_state=340)`. |
| 6 | `topic-modeling-3.ipynb` | `data/avisos-tfidf.pkl`, `data/lemmas_individual/*.txt` | `data/w2v-model.bin`, `figures/topic-modeling-3/topic_coherence_vs_k.png` | `NMF(init="nndsvd", max_iter=100000, random_state=340)` for `k = 4…15`; TC-W2V coherence using `Word2Vec(sg=1, min_count=10, seed=1, workers=1)`. Peak: `k = 5` (`0.7962`). |
| 7 | `topic-modeling-4.ipynb` | `data/lemmas_individual/*.txt` | Printed baseline topics | `LsiModel(num_topics=5, random_seed=4)` and `LdaModel(num_topics=5, random_state=0)`. |
| 8 | `time-analysis.ipynb` | `df_avisos_cholitos.csv`, `df_fuentes.csv`, `df_fuentes_por_aviso.csv` | `resumen_cobertura.csv`, `cobertura_decada.csv`, `cobertura_estacion.csv`, `cobertura_anio_estacion.csv`, `cobertura_pub.csv`, `comparacion_pub.csv`, `figures/time-analysis/*.png` | Coverage by decade (`1840s`, `1850s`, `1860s`), year, southern-hemisphere season, and publication-frequency group (`1–3` vs. `4–13`). |

## Running the Pipeline

Run from the repository root after activating the virtual environment documented in [`../README.md`](../README.md):

```bash
python3 Notebooks/run_ipynb.py
```

Each executed notebook is saved in place with refreshed outputs. If any step raises an exception, execution halts immediately, prints the traceback, and exits with status code `1`.

### Running a Single Notebook

```bash
cd Notebooks
jupyter nbconvert --to notebook --execute --inplace time-analysis.ipynb
```

### Enabling Optional MALLET Training

To run LDA training inside `topic-modeling-1.ipynb`, install MALLET and export `MALLET_PATH` before running:

```bash
export MALLET_PATH=/path/to/mallet-2.0.8/bin/mallet
python3 Notebooks/run_ipynb.py
```

## Notes on Generated Files

- `valores_columnas.pdf` embeds its generation timestamp, so it changes on every execution.
- High-resolution figures are written to `../figures/<notebook-stem>/` at 300 DPI (or 3× scale for Altair plots) and ignored by Git.
