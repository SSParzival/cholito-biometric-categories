# *“Se ha perdido un cholito”: The Analogue Origins of Biometric Categories in Runaway Advertisements for Indigenous Child Servants (Lima, 1841–1869)*

Computational pipeline, structured historical dataset, and documentation accompanying the research paper *“Se ha perdido un cholito”: The Analogue Origins of Biometric Categories in Runaway Advertisements for Indigenous Child Servants (Lima, 1841–1869)*.

The repository consolidates transcribed and manually coded 19th-century *avisos de fuga* (runaway notices) published in Lima’s newspaper *El Comercio* (1841–1869), normalises free-text physical and clothing descriptions into comparable macro-categories, applies Spanish natural language processing and topic modelling, and evaluates attribute coverage across decades, seasons, and publication frequency.

> **Content and Ethical Note.** The historical notices preserved here document coerced child domestic labour and contain harsh, pejorative, and racialised terminology (for example, *cholo/china*, *ñata*, *bocona*, *jetona*, *hocicona*). Those terms are retained solely as objects of historical and computational analysis. All individuals named in the notices lived in the 19th century; no living persons are identified.

## Repository Structure

| Path | Description | Documentation |
|---|---|---|
| [`data/`](data/) | Five anonymized source workbooks, cleaned CSV tables, lemmatised texts, serialized NLP matrices, coverage outputs, and raw-to-macro mapping PDF | [`data/README.md`](data/README.md) |
| [`Notebooks/`](Notebooks/) | Eight sequential Jupyter notebooks and the cross-platform runner (`run_ipynb.py`) | [`Notebooks/README.md`](Notebooks/README.md) |
| [`figures/`](figures/) | High-resolution (300 DPI) figures generated locally when running the pipeline (ignored by Git except its README) | [`figures/README.md`](figures/README.md) |
| [`requirements.txt`](requirements.txt) | Tested Python package versions | See [Reproducing the Results](#reproducing-the-results) |
| [`Propuesta de mapeo de columnas.pdf`](Propuesta%20de%20mapeo%20de%20columnas.pdf) | Illustrative raw-to-macro category mapping reference (38 pages) | [`data/README.md`](data/README.md) |
| [`LICENSE`](LICENSE) | Dual open license: MIT (code) and CC BY 4.0 (dataset and documentation) | See [License](#license) |

## Dataset Overview

| Artifact | Scope |
|---|---|
| `data/df_avisos_cholitos.csv` | **593 coded child records** drawn from **591 unique notices** (first published `1841-08-14` to `1869-12-24`; two notices describe two children each in the same text). Contains 42 source variables, numeric age (`edad_num`), 12 macro-categories (`*_macro`), and numeric encodings (`*_macro_num`). |
| `data/df_fuentes.csv` | **1,228 newspaper edition/page entries** (`1839-08-09` to `1869-12-24`, with three `1968` century typos corrected to `1868`). |
| `data/df_fuentes_por_aviso.csv` | **1,199 notice–publication links** (`1,195` unique `(id_aviso, edition, page)` tuples). |
| Decade distribution | `1840s`: **82** records · `1850s`: **398** records (396 unique notices) · `1860s`: **113** records. |

For the complete variable dictionary, screening counts (636 initial rows → 95 flagged cases reviewed → 42 excluded and 1 lacking a date → 593 retained), and documented inter-coder variation, see [`data/README.md`](data/README.md).

## Computational Pipeline

The pipeline executes sequentially via `Notebooks/run_ipynb.py`:

| Step | Notebook | Summary |
|---|---|---|
| 1 | `procesamiento_inicial.ipynb` | Consolidates the five workbooks, resolves ID collisions (`358` → `633`, `598` → `634`), fixes century typos (`1968` → `1868`), removes excluded records, normalises text (leaving `texto_original` unaltered), maps all 13 analytical variables, computes binary presence/absence (`phi`) correlations and chi-square tests, and exports CSVs, PDF summary, and figures. |
| 2 | `ner.ipynb` | Lemmatises `texto_original` with spaCy `es_core_news_md`, extracts `PER`/`LOC` entities and POS frequencies, and inspects keyword collocations. |
| 3 | `tf-idf.ipynb` | Builds the TF-IDF document–term matrix (`593 × 2,859`), serializes `data/avisos-tfidf.pkl`, and exports Altair term-weight charts. |
| 4 | `topic-modeling-1.ipynb` | Prepares `training.txt` for optional MALLET LDA training (runs only if `MALLET_PATH` or `mallet` is available). |
| 5 | `topic-modeling-2.ipynb` | Fits an exploratory NMF model (`k = 10`, `init="nndsvd"`, `random_state=340`) and exports per-topic term-weight figures. |
| 6 | `topic-modeling-3.ipynb` | Evaluates NMF for `k = 4…15` using TC-W2V coherence over a corpus Skip-Gram Word2Vec model (`sg=1`, `min_count=10`, `seed=1`). |
| 7 | `topic-modeling-4.ipynb` | Fits baseline LSA (`random_seed=4`) and LDA (`random_state=0`) models with `k = 5` for qualitative comparison. |
| 8 | `time-analysis.ipynb` | Computes and exports coverage tables and heatmaps by decade, year, southern-hemisphere season, and publication frequency (`1–3` vs. `4–13`). |

Detailed inputs, outputs, parameters, and seeds are documented in [`Notebooks/README.md`](Notebooks/README.md).

## Summary of Key Findings

Proportions below are computed over the records with a valid (non-null, mapped) value for each trait:

- **Age (`edad_num`):** recorded in **92.2%** of records (547/593); median **10.5** years, mean **10.54**, mode **10.0** (54/547, 9.9%); 14.4% aged 7 or younger (79/547) and 0.7% aged 20 or older (4/547).
- **Skin colour / racialised descriptor (`color_piel_macro`):** recorded in **71.3%** of records (423/593). Among those 423 records: *Cholos/Chinas* **57.4%** (243/423; 41.0% of the full corpus), *Mestizos* **12.8%** (54/423), *Trigueños/Tostados* **10.9%** (46/423), *Indígena* **9.2%** (39/423), and *Peruanos* **4.0%** (17/423).
- **Other bodily and clothing traits:** *Bajo / Pequeño* accounts for **70.8%** of height descriptions (75/106); *Grueso / Gordo / Robusto* for **62.8%** of body build (98/156); *Forma geométrica / estructura* for **75.9%** of face shape (170/224); short, cut, or shaved hair for **81.2%** of hair length (78/96). Shirt (247/593, 41.7%) and trousers (210/593, 35.4%) are the most frequent garments.
- **Temporal coverage:** Age remains stable across all three decades (`1840s`: 76/82, 92.7%; `1850s`: 367/398, 92.2%; `1860s`: 104/113, 92.0%). Physical and clothing coverage remain broadly comparable across decades, whereas `color_piel_macro` falls from 91.5% (75/82) in the 1840s and 78.9% (314/398) in the 1850s to 30.1% (34/113) in the 1860s. Post-hoc audits show this drop largely reflects differing coding conventions across the five anonymized annotators (when *chol\*/chin\** appeared in the source text, Coders 1–4 entered a matching label in `color_piel` in 47.2%–97.8% of records, compared with 0.0% for Coder 5, who coded all 1860s notices).
- **Publication frequency (`1–3` n = 541 vs. `4–13` n = 52):** Coverage does not uniformly decline among more frequently republished records (for example, eyes 25.9% vs. 36.5%, mouth 11.6% vs. 25.0%, face 37.3% vs. 42.3%, shirt 41.4% vs. 44.2%; mean notice length 84.5 vs. 102.6 words). Only skin colour is markedly lower (72.5% vs. 59.6%), and 28 of the 52 records in the `4–13` group belong to the 1860s coding block.
- **Pairwise presence/absence (`phi`) correlations:** Across the 13 analytical variables (78 pairs), **85.9%** satisfy `|φ| < 0.20` (maximum `|φ| = 0.408` for nose–mouth). The 11 pairs with `|φ| ≥ 0.20` cluster within facial traits, height–build (`0.321`), build–face (`0.245`), and shirt–trousers (`0.361`).
- **Topic modelling:** NMF with `k = 5` yields the highest TC-W2V coherence (**0.7962**) across `k = 4…15`, separating police regulations (*casa, policía, reglamento*), republication notes (*comercio, repetir* and month names), contact/reward formulas (*dar, razón, imprenta, paradero, gratificación*), facial features (*ojo, cara, nariz, boca*), and clothing (*pantalón, azul, color, sombrero, camisa*).

## Reproducing the Results

The pipeline was verified end-to-end with **Python 3.14.10** (kernel `python3`). Full execution completes in approximately 70–90 seconds on standard desktop hardware.

### 1. Prerequisites

- Python 3.14 (tested with 3.14.10; CSV outputs are identical under pandas 2.3.3 and 3.0.6).
- Internet access on the first run to download the `spaCy` Spanish model and NLTK corpora (`stopwords`, `wordnet`, `omw-1.4`).
- *(Optional)* Java and [MALLET](https://mimno.github.io/Mallet/) only if you wish to train the optional LDA model inside `topic-modeling-1.ipynb`.

### 2. Environment Setup

Create and activate an isolated virtual environment, install pinned dependencies, and download the Spanish language model:

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m spacy download es_core_news_md
```

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m spacy download es_core_news_md
```

### 3. Execute the Full Pipeline

Run all eight notebooks in dependency order from the repository root:

```bash
python3 Notebooks/run_ipynb.py
```

The runner executes each notebook with working directory `Notebooks/` (so relative paths `../data` and `../figures` resolve properly), saves outputs back into each `.ipynb`, regenerates all derived CSVs and 300 DPI figures under `figures/`, and prints `[OK] All notebooks executed successfully.` before exiting with status code `0`.

### 4. Execute a Single Notebook (Optional)

```bash
cd Notebooks
jupyter nbconvert --to notebook --execute --inplace procesamiento_inicial.ipynb
```

Ensure upstream notebooks have already been run so required intermediate files (`data/df_avisos_cholitos.csv`, `data/lemmas_individual/`, `data/avisos-tfidf.pkl`) are present.

### 5. Determinism and Reproducibility Notes

| Component | Setting | Guarantee |
|---|---|---|
| Text cleaning & string semantics | `pd.options.future.infer_string = True`; normalises both `object` and `str` columns (excluding `id_aviso`, `primera_fecha`, `texto_original`) | Identical CSVs across pandas 2.3.3 and 3.0.6 |
| ID collisions & date typos | `id_aviso` `358` → `633`, `598` → `634`; `/1968` → `/1868` in `df_fuentes.csv` | Deterministic integrity fixes applied on load |
| Fuzzy merging tie-break | `value_counts(sort=False).sort_values(ascending=False, kind="stable")` | Order-invariant across pandas versions |
| NMF (`k = 4…15` and `k = 10`) | `init="nndsvd"`, `random_state=340` | Exact reproducible factors and descriptors |
| Word2Vec (TC-W2V coherence) | `sg=1`, `min_count=10`, `seed=1`, `workers=1` | Deterministic coherence curve (`k = 5`: `0.7962`) |
| Comparative LSA / LDA (`k = 5`) | `LsiModel(random_seed=4)`, `LdaModel(random_state=0)` | Exact reproducible baseline topics |
| Input file ordering | `sorted(glob.glob(...))` | OS-independent document order |

`Notebooks/valores_columnas.pdf` embeds its generation timestamp and therefore changes bytes on every run.

## License

This repository uses a dual open license (see [`LICENSE`](LICENSE)):

- **Code** (`Notebooks/`, scripts): **MIT License**.
- **Dataset and documentation** (`data/`, `Propuesta de mapeo de columnas.pdf`, `README.md`, auxiliary READMEs, generated figures): **Creative Commons Attribution 4.0 International (CC BY 4.0)** — https://creativecommons.org/licenses/by/4.0/.
