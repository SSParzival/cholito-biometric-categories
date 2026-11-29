# Procesamiento de avisos de fuga de "cholitos"

Notebooks for the project *"Se ha perdido un cholito": construcción de categorías biométricas a partir de los "avisos de fuga" (Lima)*. The project turns 19th-century newspaper notices about runaway or lost indigenous and mestizo children ("cholitos") into a structured dataset, then studies how those notices described, identified and classified children's bodies.

## Objective

1. Consolidate the notices transcribed and annotated by the team into one clean table, with one row per notice.
2. Group the free-text descriptions of each physical trait (height, build, face, skin colour, hair, clothing...) into comparable macro-categories.
3. Describe the vocabulary of the corpus with NER, lemmatisation, TF-IDF and topic models.
4. Measure how often each trait is described, and how that coverage changes by decade, season and number of times a notice was republished.

The results describe how the notices represented children, not the children themselves: the categories ("cholo", "indio", "mestizo", "trigueño") record the social hierarchies of the people who wrote the notices.

## Data

| File | Content |
|---|---|
| `data/cholitos_1.xlsx` … `cholitos_5.xlsx` | Source workbooks, one per annotator. Sheets: `Aviso` (notice text and coded traits), `Fuente` (edition, page, date), `FuentesPorAviso` (each publication of a notice). |
| `data/df_avisos_cholitos.csv` | Clean table: 593 notices, first published between 1841-08-14 and 1869-12-24, with raw traits, macro-categories and numeric codes. |
| `data/df_fuentes.csv`, `data/df_fuentes_por_aviso.csv` | 1,228 newspaper editions/pages and 1,199 notice–publication links. |
| `data/lemmas_individual/`, `data/df_avisos_cholitos-lemmatized.txt` | Lemmatised text, one file per notice and one for the whole corpus. |
| `data/avisos-tfidf.pkl`, `data/w2v-model.bin` | TF-IDF matrix and Word2Vec model used by the topic-modelling notebooks. |
| `data/cobertura_*.csv`, `data/resumen_cobertura.csv`, `data/comparacion_pub.csv` | Coverage tables from `time-analysis.ipynb`. |
| `Propuesta de mapeo de columnas.pdf` | Proposed mapping from raw descriptions to macro-categories. |

All the data is published. The notices come from printed newspapers from 1841–1869, so every named person died long ago; names and addresses are part of the historical source and the NER notebook needs them. No living persons are identified. The workshop slides (`DiegoSalazarMatíasValenzuela_Taller.pdf`) are excluded from the repository.

## Methodology

The notebooks run in this order (`Notebooks/run_ipynb.py` executes them in sequence):

| Notebook | What it does |
|---|---|
| `procesamiento_inicial.ipynb` | Merges the five workbooks, removes the 42 notices listed for exclusion, normalises null values, dates and text, maps each trait to macro-categories, runs chi-square tests between traits, and exports the CSVs plus a PDF of unique values. |
| `ner.ipynb` | spaCy `es_core_news_md`: lemmatisation, named entities (people, places), most frequent adjectives, nouns and verbs, and the words next to keywords such as *cholito*, *pequeño* or *amarillo*. |
| `tf-idf.ipynb` | TF-IDF over the lemmatised notices (Spanish stop words, accents removed); top terms overall and per notice. |
| `topic-modeling-1.ipynb` | Builds the MALLET training file. Training only runs if MALLET is installed (`MALLET_PATH` or `mallet` on `PATH`). |
| `topic-modeling-2.ipynb` | NMF with k = 10 over the TF-IDF matrix: top terms and most representative notices per topic. |
| `topic-modeling-3.ipynb` | NMF for k = 4…15, scored by topic coherence with a Word2Vec model trained on the corpus. |
| `topic-modeling-4.ipynb` | LSA and LDA (gensim) with 5 topics, for comparison. |
| `time-analysis.ipynb` | Coverage of each trait by decade, year, southern-hemisphere season and publication frequency. |

Figures are written to `figures/<notebook>/` when the notebooks run.

## Results

Shares are computed over the notices where the trait is described:

- Height: 71.9 % "short/small" (64 notices describe height).
- Build: 58.7 % "stout/fat/robust" (92 notices).
- Skin colour / group: "cholo/china" 67.9 %, "mestizo" 11.1 %, "trigueño/tostado" 6.6 % (333 notices).
- Age: 543 notices give an age, with a median of 10.5 years; 14.5 % are 7 or younger and 0.7 % are 20 or older.
- Face, eyes, nose and mouth are the most frequently described facial traits. Short, cut or shaved hair is common (81 % of the 59 notices that describe hair length).
- Shirt and trousers are the most repeated garments, but they appear in fewer notices than the bodily traits (123 and 73 notices).
- Age is described in about 92 % of notices in every period. Skin colour averages 48 % coverage, with a standard deviation of 42 points across periods. Notices that describe skin colour, build or height were republished slightly fewer times on average than those that do not (1.67 vs 2.23 publications for skin colour).
- NMF topics separate physical description (*ojo, cara, nariz, boca*), clothing (*pantalón, azul, sombrero, camisa*), the reward/contact formula (*dar razón, imprenta, paradero, gratificación*), police regulations (*reglamento, policía, multa*) and republication notes (*comercio, repetir* + month names). Coherence peaks at k = 5.

## How to reproduce

Tested with Python 3.14.10 (the `python3` kernel, shown as "Python 3.14 (global)").

```bash
pip install -r requirements.txt
python -m spacy download es_core_news_md
python Notebooks/run_ipynb.py
```

The notebooks download the NLTK `stopwords`, `wordnet` and `omw-1.4` corpora on first use, so that first run needs internet access. `run_ipynb.py` runs every notebook from the `Notebooks/` directory, because paths are relative (`../data`), and saves the outputs back into each notebook. To run a single notebook:

```bash
cd Notebooks && jupyter nbconvert --to notebook --execute --inplace procesamiento_inicial.ipynb
```

### Reproducibility notes

- The published outputs were first produced with pandas 3, where text columns use the `str` dtype. The cleaning step only normalises (lowercase, accent removal, fuzzy merging) columns whose dtype is `object`, so in pandas 3 most text columns pass through unchanged. The notebooks enable pandas 3 string semantics (`pd.options.future.infer_string`), so pandas 2.3 gives the same tables. The full pipeline gives identical CSVs with pandas 2.3.3 and 3.0.6.
- NMF, LSA, LDA and Word2Vec use fixed seeds, and file lists are sorted, so repeated runs give the same output. The NMF seed (340) and the LSA seed (4) reproduce the published topics exactly. The original LDA and Word2Vec runs were unseeded, so the LDA topics and the coherence scores (by up to 0.03) in `topic-modeling-3/4` differ slightly from the first published run. k = 5 remains the best number of topics.
- `Notebooks/valores_columnas.pdf` records its generation time, so it changes on every run.
