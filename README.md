# STMLS tutorials

Learn to reconstruct a planar section or a three-dimensional slab with [STMLS](https://github.com/Ch1n-X1/STMLS). Both notebooks include measured inputs, cross-validation, predictions and expression maps.

[**Online documentation**](https://stmls-tutorial.readthedocs.io/en/latest/) · [Install and run](https://stmls-tutorial.readthedocs.io/en/latest/install.html) · [Input data and credits](https://stmls-tutorial.readthedocs.io/en/latest/inputs.html)

![Gda expression in two measured MERFISH sections and the virtual plane at −10 µm](docs/_static/preoptic.png)

## Executed notebooks

- [MERFISH mouse preoptic area](https://stmls-tutorial.readthedocs.io/en/latest/notebooks/00_mouse_preoptic.html) · Predict 5,338 cells at −10 µm and plot *Gda*.
- [Deep-STARmap mouse brain volume](https://stmls-tutorial.readthedocs.io/en/latest/notebooks/01_mouse_brain.html) · Predict 9,912 cells around depth index 110 and plot *TTR*.

## Getting started

The examples run on a CPU. Clone both repositories into the same parent directory and install STMLS with the tutorial dependencies.

```bash
git clone https://github.com/Ch1n-X1/STMLS.git
git clone https://github.com/Ch1n-X1/STMLS_tutorial.git
conda create -n stmls python=3.10 pip -y
conda activate stmls
cd STMLS
python -m pip install ".[tutorial]" -c constraints-tested.txt
cd ../STMLS_tutorial
python -m jupyterlab notebooks
```

Open either notebook and run the cells in order. The final cell writes the predicted section and run settings to `outputs/`.

To read offline, extract [STMLS-docs.zip](STMLS-docs.zip) and open `index.html`.

## Citation

If you use STMLS in your research, please cite the accompanying manuscript.

Chen, X., & Zhang, S. (2026). *STMLS reconstructs continuous 3D tissue from sparse spatial transcriptomic sections*. Unpublished manuscript.

[Citation metadata](CITATION.cff) · [Original dataset citations](notebooks/inputs/README.md)

## License

The tutorial code and original documentation are distributed under the [MIT License](LICENSE).
The example data retain their original terms. The MERFISH inputs are available under
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), and the Deep-STARmap inputs
are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
See [input data and credits](notebooks/inputs/README.md) for sources and preprocessing.
The offline website includes [third-party notices](docs/_static/THIRD_PARTY_NOTICES.txt).
