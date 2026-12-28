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
| `data/df_avisos_cholitos.csv` | Clean table: 593 coded child records from 591 unique notices (`id_aviso` 123 and 206 each contain two children from the same notice text), first published between 1841-08-14 and 1869-12-24, with raw traits, macro-categories and numeric codes. |
| `data/df_fuentes.csv`, `data/df_fuentes_por_aviso.csv` | 1,228 newspaper editions/pages (1839-08-09 to 1869-12-24, correcting three `1968` century typos to `1868`) and 1,199 notice–publication links (1,195 unique tuples). |
| `data/lemmas_individual/`, `data/df_avisos_cholitos-lemmatized.txt` | Lemmatised text, one file per record and one for the whole corpus. |
| `data/avisos-tfidf.pkl`, `data/w2v-model.bin` | TF-IDF matrix (593 × 2,859) and Word2Vec model (362 terms, `sg=1`, `min_count=10`) used by the topic-modelling notebooks. |
| `data/cobertura_*.csv`, `data/resumen_cobertura.csv`, `data/comparacion_pub.csv` | Coverage tables by decade, season, year-season, and publication-frequency group (`1–3` vs `4–13` publications) from `time-analysis.ipynb`. |
| `Propuesta de mapeo de columnas.pdf` | Proposed mapping from raw descriptions to macro-categories. |

### Content note

These historical notices (Lima, 1841–1869) document coerced child domestic labour and contain harsh, pejorative, and racialised terminology (*cholo/china*, *ñata*, *bocona*, *jetona*, etc.). Those terms are preserved strictly as objects of historical and computational analysis. All named individuals lived in the 19th century; no living persons are identified.

## Methodology

The notebooks run in this order (`Notebooks/run_ipynb.py` executes them in sequence):

| Notebook | What it does |
|---|---|
| `procesamiento_inicial.ipynb` | Merges the five workbooks, resolves two accidental `id_aviso` collisions (`358` → `633`, `598` → `634`), removes the 42 excluded IDs and 1 row missing `primera_fecha`, normalises null values, dates and text across both `object` and pandas 3 `str` columns (leaving `texto_original` untouched), maps all 13 analytical variables to macro-categories/numeric age, computes a binary presence/absence (phi) correlation matrix and chi-square tests, and exports the CSVs plus a PDF of unique values. |
| `ner.ipynb` | spaCy `es_core_news_md`: lemmatisation, named entities (people, places), most frequent adjectives, nouns and verbs, and the words next to keywords such as *cholito*, *pequeño* or *amarillo*. |
| `tf-idf.ipynb` | TF-IDF over the lemmatised notices (Spanish stop words, accents removed); top terms overall and per notice. |
| `topic-modeling-1.ipynb` | Builds the MALLET training file. Training only runs if MALLET is installed (`MALLET_PATH` or `mallet` on `PATH`). |
| `topic-modeling-2.ipynb` | NMF with k = 10 over the TF-IDF matrix: top terms and most representative notices per topic. |
| `topic-modeling-3.ipynb` | NMF (`init="nndsvd"`, `max_iter=100000`, `random_state=340`) for k = 4…15, scored by TC-W2V topic coherence (mean pairwise cosine similarity of top-10 terms in a Skip-Gram Word2Vec model trained on the corpus). |
| `topic-modeling-4.ipynb` | LSA and LDA (gensim) with 5 topics, for comparison. |
| `time-analysis.ipynb` | Coverage of each trait by decade (`1840s` n=82, `1850s` n=398, `1860s` n=113), year, southern-hemisphere season and publication-frequency group (`1–3` n=541 vs `4–13` n=52). |

Figures are written to `figures/<notebook>/` at 300 DPI when the notebooks run.

## Results

Shares below are computed over the records where each trait is described (non-null and mapped):

- **Height (`estatura_macro`):** 70.8% *Bajo / Pequeño* (75/106).
- **Build (`complexion_macro`):** 62.8% *Grueso / Gordo / Robusto* (98/156).
- **Skin colour / group (`color_piel_macro`):** recorded in 71.3% of records (423/593); among those, *Cholos/Chinas* 57.4% (243/423; 41.0% of the full corpus), *Mestizos* 12.8% (54/423), *Trigueños/Tostados* 10.9% (46/423), *Indígena* 9.2% (39/423), and *Peruanos* 4.0% (17/423). Note that coding conventions for the label *cholito/a* varied sharply across the five annotators, especially in the 1860s (`cholitos_5.xlsx`).
- **Age (`edad_num`):** 547/593 records (92.2%), median 10.5 years, mean 10.54, mode 10.0 (54/547, 9.9%); 14.4% are 7 or younger (79/547) and 0.7% are 20 or older (4/547).
- **Face and hair:** *Forma geométrica / estructura* is the modal face descriptor (170/224, 75.9%). Short, cut or shaved hair represents 81.2% of records specifying hair length (78/96).
- **Clothing:** Shirt (247/593, 41.7%) and trousers (210/593, 35.4%) appear frequently overall; *Camisa* (90/247, 36.4%) and *Azul* (39/210, 18.6%) are their modal categories.
- **Temporal coverage:** Age is consistently above 92% in every decade (1840s: 76/82, 92.7%; 1850s: 367/398, 92.2%; 1860s: 104/113, 92.0%). Skin colour drops from 91.5% (75/82) in the 1840s and 78.9% (314/398) in the 1850s to 30.1% (34/113) in the 1860s, largely reflecting annotator differences in `cholitos_5.xlsx`. Mean coverage across decades for skin colour is 66.8% (SD 32.4 pp).
- **Publication frequency (`1–3` n=541 vs `4–13` n=52):** Only skin colour declines clearly between groups (72.5% vs 59.6%; mean publications 1.76 vs 2.26), and that difference is confounded with decade/annotator (28 of 52 frequently republished records belong to the 1860s). Other traits are flat or higher in the `4–13` group (e.g., eyes 25.9% vs 36.5%, mouth 11.6% vs 25.0%, face 37.3% vs 42.3%), and average notice length is higher (102.6 vs 84.5 words).
- **Presence/absence (phi) correlations:** Across 13 coded variables (78 pairs), 85.9% have |r| < 0.20 (max |r| = 0.408 for nose–mouth). The 11 pairs with |r| ≥ 0.20 cluster within facial traits, stature–build (0.321), and shirt–trousers (0.361).
- **Topics:** NMF separates police regulations (*casa, policía, reglamento*), republication notes (*comercio, repetir* + month names), the reward/contact formula (*dar, razón, imprenta, paradero, gratificación*), facial description (*ojo, cara, nariz, boca*), and clothing (*pantalón, azul, color, sombrero, camisa*). TC-W2V coherence peaks at k = 5 (0.7962).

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

- Prior exports ran with pandas 3 string semantics (`dtype == "str"`), which caused the `dtype == "object"` cleaning guard to skip normalisation (lowercase, accent stripping, fuzzy merging) on most columns — leaving 1860s records (`cholitos_5.xlsx`) unmapped as `Desconocido`. That guard is now fixed to normalise both `object` and `str` columns (excluding `id_aviso`, `primera_fecha`, and `texto_original`), and macro-mapping dictionaries cover all valid non-null entries except 2 bare `"ojos"` strings.
- Two accidental `id_aviso` collisions (`358` → `633` for *Peta*, `598` → `634` for *Felipe Rodriguez*) are resolved deterministically in `procesamiento_inicial.ipynb`, and three `1968` century typos in `df_fuentes.csv` are corrected to `1868`.
- NMF, LSA, LDA and Word2Vec use fixed seeds, and file lists are sorted, so repeated runs produce identical outputs.
- `Notebooks/valores_columnas.pdf` records its generation time, so it changes on every run.

## License

This repository uses a dual open license (see [`LICENSE`](LICENSE)):

- **Code** (`Notebooks/`, scripts): **MIT License**.
- **Dataset & Documentation** (`data/`, `Propuesta de mapeo de columnas.pdf`, `README.md`): **Creative Commons Attribution 4.0 International (CC BY 4.0)** — https://creativecommons.org/licenses/by/4.0/.
