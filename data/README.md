# Dataset Card and Codebook (`data/`)

This directory contains the anonymized source workbooks, cleaned structured datasets, lemmatised texts, serialized NLP artifacts, and aggregated coverage tables for *“Se ha perdido un cholito”: The Analogue Origins of Biometric Categories in Runaway Advertisements for Indigenous Child Servants (Lima, 1841–1869)*.

> **Content Note.** Historical runaway notices describe coerced child domestic labour and include harsh, pejorative, and racialised terminology (*cholo/china*, *ñata*, *bocona*, *jetona*, *hocicona*). All original terms are retained strictly as historical and analytical evidence. All named individuals lived in the 19th century.

## 1. File Inventory

### Source Workbooks (Excel)

Each workbook contains three sheets: `Aviso` (transcribed text and coded variables), `Fuente` (newspaper edition, page, and date), and `FuentesPorAviso` (notice–publication linkage). Coders are identified solely by anonymized labels:

| File | Annotator | Raw Rows (`Aviso`) | Retained Records (Post-Screening) | Primary Period Covered |
|---|---|---:|---:|---|
| `cholitos_1.xlsx` | Coder 1 | 127 | 107 | 1840s – early 1850s |
| `cholitos_2.xlsx` | Coder 2 | 129 | 128 | 1850–1854 |
| `cholitos_3.xlsx` | Coder 3 | 128 | 127 | 1850–1858 |
| `cholitos_4.xlsx` | Coder 4 | 127 | 117 | 1858–1859 |
| `cholitos_5.xlsx` | Coder 5 | 125 | 114 | 1860–1869 (plus 1 record from 1859) |
| **Total** | **5 coders** | **636** | **593** | **1841–1869** |

### Derived Structured Tables (CSV, UTF-8)

| File | Rows | Columns | Description |
|---|---:|---:|---|
| `df_avisos_cholitos.csv` | 593 | 67 | Master analysis table: one row per coded child record (591 unique notices). |
| `df_fuentes.csv` | 1,228 | 3 | Newspaper editions and pages (`1839-08-09` to `1869-12-24`). |
| `df_fuentes_por_aviso.csv` | 1,199 | 3 | Notice–publication links (`1,195` unique tuples). |
| `resumen_cobertura.csv` | 13 | 6 | Mean, SD, min, and max coverage across decades for the 13 analytical variables. |
| `cobertura_decada.csv` | 39 | 5 | Coverage (`n_informativos`, `n_total`, `cobertura`) by decade (`1840s`, `1850s`, `1860s`). |
| `cobertura_estacion.csv` | 52 | 5 | Coverage by southern-hemisphere season (`Verano`, `Otoño`, `Invierno`, `Primavera`). |
| `cobertura_anio_estacion.csv` | 1,118 | 5 | Coverage by year–season combination. |
| `cobertura_pub.csv` | 26 | 5 | Coverage by publication-frequency group (`1–3 publications`, `4–13 publications`). |
| `comparacion_pub.csv` | 13 | 6 | Mean publication count when each variable is present vs. absent. |

### Text and Model Artifacts

| Path | Description |
|---|---|
| `lemmas_individual/text_<idx>.txt` | 593 lemmatised documents (one per row in `df_avisos_cholitos.csv`, `latin-1`). |
| `df_avisos_cholitos-lemmatized.txt` | Concatenated lemmatised corpus (`latin-1`). |
| `avisos-tfidf.pkl` | Joblib tuple `(tfidf_matrix, terms, text_titles)` with shape `593 × 2,859`. |
| `w2v-model.bin` | Gensim Skip-Gram Word2Vec model (`362` terms, `sg=1`, `min_count=10`, `seed=1`, `workers=1`). |
| `topic-model-output/avisos_cholitos/training.txt` | Preprocessed UTF-8 training corpus prepared for optional MALLET LDA. |
| `valores_prominentes.png` | Summary graphic of modal values across the 13 analytical variables (300 DPI). |

## 2. Screening and Data-Integrity Adjustments

1. **Exclusion screening:** 95 rows flagged during coding (highlighted in yellow/red due to demographic or conceptual ambiguity) were reviewed with the project's lead historians. By default, doubtful records were excluded unless textual evidence disconfirmed the concern: **42 IDs excluded** (`cholitos_1`: 20, `cholitos_2`: 1, `cholitos_3`: 0, `cholitos_4`: 10, `cholitos_5`: 11) and **53 flagged records retained**. One additional record lacking `primera_fecha` (`id_aviso = 275`) was dropped during date validation (`636 − 42 − 1 = 593`).
2. **Multi-child notices vs. identifier collisions:** Two notices describe two children in the same text (`id_aviso` `123` and `206`) and are intentionally stored as two child records sharing one notice ID (**593 child records across 591 unique notices**). Two accidental ID collisions between distinct notices in the source workbooks were reassigned deterministically in `Notebooks/procesamiento_inicial.ipynb`: `id_aviso 358` (*Peta*, `1857-12-22`) → `633` and `id_aviso 598` (*Felipe Rodriguez*, `1869-02-11`) → `634`, together with their matching `FuentesPorAviso` entries.
3. **Date typo corrections:** Three `1968` century typos in `cholitos_5.xlsx` (`Fuente` sheet) were corrected to `1868` in `df_fuentes.csv`.
4. **Raw text preservation:** `texto_original` is never lowercased, accent-stripped, or fuzzy-merged, ensuring faithful input for NER, TF-IDF, and topic modelling.
5. **Repeated notices and transcription rule:** For every repeated notice, the text of its earliest appearance (`primera_fecha`) was always transcribed; later printings were logged by edition and page only, and their full texts were not archived separately.

## 3. Schema of `df_avisos_cholitos.csv`

### Core Identifiers and Text (4 columns)
- `id_aviso` (`int64`): Notice identifier (`591` unique values across `593` child records).
- `primera_fecha` (`date`, `YYYY-MM-DD`): Earliest linked publication date (`1841-08-14` to `1869-12-24`).
- `texto_original` (`str`): Unaltered transcribed notice text in Spanish.
- `titulo` (`category`): Headline printed above the notice (if present).

### Demographic, Origin, and Racialised Descriptors (5 columns)
- `nombre`: Child's name (if stated).
- `sexo`: Sex coded from text (`m`, `f`, mixed for multi-child notices).
- `edad`: Raw age expression as written in the notice.
- `origen`: Stated geographic provenance (for example, highland province or city).
- `color_piel`: Raw skin-colour or caste/ethnic descriptor.

### Physical, Distinctive-Mark, and Clothing Source Columns (33 columns)
- **Body and stature:** `estatura`, `complexion`, `cabeza`, `brazos`, `orejas` (merged from `oreja` and `orejas`).
- **Facial features:** `cara`, `ojos`, `cejas`, `pestañas`, `nariz`, `boca`, `labios`, `dientes`, `frente`, `menton`.
- **Hair:** `color_cabello`, `longitud_cabello`, `textura_cabello`, `peinado`.
- **Identifying marks:** `cicatrices`, `viruelas`, `manchas`, `verrugas`, `quemaduras`, `amputaciones` (the empty `tatuajes` column was dropped).
- **Clothing and accessories:** `camisa`, `pantalon`, `calzado`, `poncho`, `sombrero`, `pañuelo`, `accesorios`, `traje`.

### Analytical Variables (13 columns) and Numeric Encodings (12 columns)
- `edad_num` (`float` / `"Desconocido"`): Numeric age parsed from `edad` (midpoint for ranges such as `"10 a 11 años"` → `10.5`).
- Macro-coded categorical columns (`*_macro`, with `"Desconocido"` denoting missing or unmapped): `estatura_macro`, `complexion_macro`, `cara_macro`, `ojos_macro`, `nariz_macro`, `boca_macro`, `frente_macro`, `longitud_cabello_macro`, `peinado_macro`, `camisa_macro`, `pantalon_macro`, `color_piel_macro`.
- Corresponding integer label encodings (`*_macro_num`), retained for schema compatibility (note that pairwise correlations in `procesamiento_inicial.ipynb` use **binary presence/absence `phi`**, not these integer codes).

Illustrative raw-to-macro mapping examples appear in `../Propuesta de mapeo de columnas.pdf`; the authoritative dictionaries reside in `Notebooks/procesamiento_inicial.ipynb`.

## 4. Schema of Auxiliary Tables

- **`df_fuentes.csv`:** `numero_edicion_fuente` (`int64`), `numero_pagina_fuente` (`int64`), `fecha` (`date`, `YYYY-MM-DD`).
- **`df_fuentes_por_aviso.csv`:** `id_aviso` (`int64`), `numero_edicion_fuente` (`int64`), `numero_pagina_fuente` (`int64`).

## 5. Known Limitations

- **No blind double-coding:** Each workbook was assigned to one coder without a blind double-coded sub-sample, so formal inter-coder reliability indices cannot be computed.
- **Coder variation on `color_piel`:** When `chol*` or `chin*` appeared in `texto_original`, Coders 1–4 entered a matching label in `color_piel` in 84.0%, 97.8%, 47.2%, and 78.2% of records, respectively, whereas Coder 5 (all 1860s notices) did so in 0.0% of records. This divergence drives the sharp drop in `color_piel` coverage in the 1860s (30.1%) and confounds the publication-frequency comparison (`28/52` records in the `4–13` group come from `cholitos_5.xlsx`).
- **Truncated 1840s republication counts:** `cholitos_1.xlsx` linked only one edition per notice in `FuentesPorAviso` (max = 1), even though its `Fuente` sheet lists 343 edition rows.
- **Unmapped residuals:** Across all 13 analytical variables, every non-null descriptive string is mapped except two bare `"ojos"` entries lacking an adjective or qualifier.
