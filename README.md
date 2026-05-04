# DGE Bootstrap Analysis Pipeline

**Author:** Nina Gilshteyn, M.S.  
**Affiliation:** Deeds Lab, UCLA — Department of Integrative Biology & Physiology  
**Status:** Manuscript in preparation — "The Biology is in The Tails: Skewness and Upregulation in scRNA-seq Data"  
Based on: Gilshteyn, N. (2024). *The Biology is in The Tails: Skewness and Upregulation in scRNA-seq*. UCLA. ProQuest ID: Gilshteyn_ucla_0031N_23577. Merritt ID: ark:/13030/m5b96p3g. Retrieved from https://escholarship.org/uc/item/8p46s4ck  
**Profile:** [ninagilshteyn.github.io](https://ninagilshteyn.github.io) · [github.com/NinaGilshteyn](https://github.com/NinaGilshteyn)

A pipeline for differential gene expression analysis using bootstrap resampling (null hypothesis significance testing). Designed for HPC environments with parallel job submission via Sun Grid Engine (SGE).

## Overview

This pipeline compares RNA-seq expression distributions between two experimental conditions. For each gene, it:

1. Visualizes overlaid expression distributions
2. Computes observed statistics (mean difference, median difference, and a combined "metaweight")
3. Generates a null distribution via 50,000 resampling simulations across 200 parallel HPC jobs
4. Calculates two-sided p-values and produces publication-ready figures

The "metaweight" statistic is defined as `|Δmean| - |Δmedian|`, combining location and distributional shape differences into a single effect size metric.

## Repository Structure

```
DGE_repo/
├── modules/
│   ├── mod_2Gene_Comparison.py        # Core bootstrap/NHST statistical functions
│   ├── FINAL_overlay_function.py      # Overlaid histogram plotting
│   └── FINAL_mod_adobe_axis_size.py   # Figure sizing for Adobe Illustrator
│
├── STEP1_FINAL_FIG5_new_run_this_HISToverlay.py  # Generate overlay histograms + observed stats
├── STEP2_FINAL_FNA_submittter.sh                 # Submit 200 parallel HPC jobs
├── STEP3_job_output_processer_FINAL.sh           # Aggregate job outputs into one CSV
├── STEP4_FINAL_FNA_HIST.py                       # Calculate p-values + final figure
│
├── FINAL_FIG5_new_run_this_BIGBOX.py  # Run bootstrap on a single gene (used by HPC jobs)
└── submit_FNA.sh                      # SGE job wrapper called by STEP2
```

## Pipeline Steps

### STEP 1 — Overlay histograms and observed statistics

```bash
python STEP1_FINAL_FIG5_new_run_this_HISToverlay.py
```

Loads expression matrices for two conditions, generates overlaid histograms for marker genes, and computes observed Δmean, Δmedian, and metaweight values.

### STEP 2 — Submit parallel bootstrap jobs

Set parameters in `FINAL_FIG5_new_run_this_BIGBOX.py` first, then:

```bash
bash STEP2_FINAL_FNA_submittter.sh
```

Submits 200 SGE array jobs via `qsub`. Each job runs 50,000 bootstrap simulations, for ~10 million total simulations per gene.

### STEP 3 — Aggregate job outputs

```bash
bash STEP3_job_output_processer_FINAL.sh
```

Concatenates the per-job CSV outputs into a single aggregated file for downstream analysis.

### STEP 4 — P-values and final figures

```bash
python STEP4_FINAL_FNA_HIST.py
```

Loads the aggregated bootstrap distribution, computes two-sided p-values, and generates publication-quality histogram figures.

## Dependencies

**Python 3** with:
- `pandas`
- `numpy`
- `matplotlib`
- `seaborn`

**Infrastructure:**
- Conda environment named `project` (loaded automatically by job scripts)
- Sun Grid Engine (`qsub`) for HPC job submission

## Outputs

- **EPS** vector figures (for Adobe Illustrator editing)
- **PNG** raster figures (for quick verification)
- **CSV** files containing simulated null distributions and aggregated results

## Publication

If you use this software in your research, please cite:

> Gilshteyn, N. & Deeds, E.J. (in preparation). The Biology is in The Tails: Skewness and Upregulation in scRNA-seq Data.

This work is also based on the 2024 UCLA Master's thesis by Nina Gilshteyn, available through eScholarship (ark:/13030/m5b96p3g).

## License

This software is released under the **DGE Bootstrap Analysis Pipeline Commercial Use License**.

Free for academic and non-commercial research use. Commercial use requires a separate written license agreement.

Contact [ninagilshteyn@gmail.com](mailto:ninagilshteyn@gmail.com) to obtain a commercial license.

See the [CommercialLicense](./CommercialLicense) file for full terms.

## Modules

### `mod_2Gene_Comparison.py`

Core statistical library (by Nina Gilshteyn). Provides:

- `bootstrap(data1, data2, n_sim)` — Resamples from a pooled null distribution and returns simulated Δmean, Δmedian, and metaweight values with 99% confidence intervals
- `pval(observed, simulated)` — Computes a two-sided p-value from the bootstrap null distribution
- `get_image_only(...)` — Generates histograms from pre-computed simulation results

### `FINAL_overlay_function.py`

Plots overlaid expression histograms with colorblind-friendly colors (ColorBrewer palette: purple `#332288` vs. cyan `#88CCEE`), log-scale y-axis, and configurable bin widths.

### `FINAL_mod_adobe_axis_size.py`

Converts figure dimensions from points to inches for precise sizing to Adobe Illustrator canvas specifications.
