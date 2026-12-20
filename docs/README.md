# STMLS tutorials

Generate virtual spatial transcriptomics sections with [STMLS](https://github.com/Ch1n-X1/STMLS).

![Gda expression in two measured MERFISH sections and the virtual plane at −10 µm](_static/preoptic.png)

## Tutorials and documentation

[Online documentation](https://stmls-tutorial.readthedocs.io/en/latest/) · [Install and run](install.md) · [Offline website](../STMLS-docs.zip)

- [MERFISH mouse preoptic area](https://stmls-tutorial.readthedocs.io/en/latest/notebooks/00_mouse_preoptic.html)
- [Deep-STARmap mouse brain volume](https://stmls-tutorial.readthedocs.io/en/latest/notebooks/01_mouse_brain.html)

[Input data and credits](../notebooks/inputs/README.md)

## Build the website

Use Python 3.11 in a separate environment. From the tutorial repository root, run

```bash
python -m pip install -r docs/requirements.txt
python -m sphinx -W -b html docs _build/html
```

Open `_build/html/index.html`. The build uses the saved outputs. After editing a notebook, restart its kernel, run all cells and save it before building.
