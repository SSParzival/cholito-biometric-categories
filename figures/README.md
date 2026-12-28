# Exported Figures (`figures/`)

All figures in this directory are generated locally at publication resolution (300 DPI for Matplotlib/Seaborn; 3× scale factor for Altair) when running `python3 Notebooks/run_ipynb.py`. Individual image and PDF artifacts are excluded from version control via `.gitignore` and can be reproduced identically at any time.

## Subdirectories

| Subdirectory | Source Notebook | Contents |
|---|---|---|
| `procesamiento_inicial/` | `Notebooks/procesamiento_inicial.ipynb` | Missing-values heatmap, binary presence/absence (`phi`) correlation matrix, per-variable category distributions, non-null counts bar chart, modal values summary, and copy of `valores_columnas.pdf`. |
| `tf-idf/` | `Notebooks/tf-idf.ipynb` | Top 30 corpus terms by maximum TF-IDF score and top-10 terms per document heatmap. |
| `topic-modeling-2/` | `Notebooks/topic-modeling-2.ipynb` | Top-10 term-weight horizontal bar charts for the exploratory `k = 10` NMF run (`topic_01`–`topic_10`). |
| `topic-modeling-3/` | `Notebooks/topic-modeling-3.ipynb` | Mean TC-W2V topic coherence across `k = 4…15` NMF models with the `k = 5` peak (`0.796`) annotated. |
| `time-analysis/` | `Notebooks/time-analysis.ipynb` | Attribute coverage heatmaps by decade, season, year, and publication-frequency group (`1–3` vs. `4–13`), plus top-value evolution charts. |

## Manuscript Figure Mapping

Figures referenced in *“Se ha perdido un cholito”: The Analogue Origins of Biometric Categories in Runaway Advertisements for Indigenous Child Servants (Lima, 1841–1869)*:

| Manuscript Location | File Path | Resolution (px) | Aspect Ratio | DPI |
|---|---|---:|---:|---:|
| Figure 2 (Missingness heatmap) | `procesamiento_inicial/missing_values_heatmap.png` | 4384 × 2561 | 1.71 | 300 |
| Appendix Figure A1 (NMF TC-W2V coherence) | `topic-modeling-3/topic_coherence_vs_k.png` | 3832 × 1974 | 1.94 | 300 |
| Appendix Figure A2 (Binary `phi` correlation) | `procesamiento_inicial/correlation_matrix_attributes.png` | 3911 × 3275 | 1.19 | 300 |
| Supporting Table 1 / 4 heatmap | `time-analysis/coverage_by_decade.png` | 3434 × 2296 | 1.50 | 300 |
| Supporting Table 3 heatmap | `time-analysis/coverage_by_publication_frequency.png` | 3179 × 2295 | 1.39 | 300 |
| Supporting Section 5.2 distribution | `procesamiento_inicial/distribution_color_piel_macro.png` | 3566 × 2073 | 1.72 | 300 |
