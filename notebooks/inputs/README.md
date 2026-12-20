# Tutorial inputs

Both H5AD files contain measured inputs for one STMLS example. Open the notebooks in `notebooks/` to use the files directly. Each row is a cell. The same gene order applies to all sections in each file.

| AnnData field | Contents |
| --- | --- |
| `X` | Sparse expression matrix on the scale used for reconstruction |
| `var_names` | Gene names in matrix column order |
| `obs_names` | Unique cell IDs |
| `obs["section"]` | Input plane or slab ID |
| `obs["cell_type"]` | Measured cell-type annotation |
| `obsm["spatial3d"]` | Registered or native XYZ coordinates |

## Mouse preoptic region · `preoptic.h5ad`

Moffitt, Jeffrey R., et al. (2018). [Data from: Molecular, spatial and functional single-cell profiling of the hypothalamic preoptic region](https://doi.org/10.5061/dryad.8t8s248). Dryad. [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

The tutorial uses 26,491 cells and 155 genes from animal 1. Adjacent sections were aligned with PASTE2 and all nine were stacked before the five inputs were selected. Their depths are −210, −110, −60, +40 and +190 µm. The expression matrix contains the supplied signals after `log1p`. The example requests 5,338 cells at −10 µm.

## Mouse brain volume · `deep_starmap.h5ad`

Sui, Xin, Jennifer Lo, Shuchen Luo, Yichun He, Zefang Tang, Zuwan Lin, Daniel Barabasi, Yiming Zhou, Wendy Wang, Jia Liu and Xiao Wang (2025). [Scalable spatial single-cell transcriptomics and translatomics in 3D thick tissue blocks](https://doi.org/10.5281/zenodo.16783355). Zenodo. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The tutorial adapts the Deep-STARmap brain expression and spatial tables into a single AnnData file. Counts were normalized to 10,000 per cell and transformed with `log1p`, retaining all 1,017 genes. Seven ten-index slabs were selected from the volume, giving 74,486 cells. For each center in 10, 40, 70, 100, 130, 160 and 190, the slab includes depths from center − 5 (inclusive) to center + 5 (exclusive). The example requests 9,912 cells at depth index 110.

The original data terms listed above apply to these inputs. Please credit the relevant dataset when reusing it.
