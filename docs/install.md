# Install and run STMLS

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

Open either notebook and run the cells from top to bottom. JupyterLab starts in the folder that contains the two notebooks and their `inputs/` directory. Both measured datasets are included.

- **MERFISH** generates a planar section at −10 µm and plots *Gda*.
- **Deep-STARmap** generates a 3D slab around depth index 110 and plots *TTR*.

Each notebook uses four CPU threads. The progress messages show completed folds, parameter selection, fitting and reconstruction. Times depend on your hardware.

The last cell saves an NPZ file in `outputs/` with coordinates, expression, gene names and label probabilities. Its companion `.audit.json` records the run settings. Change the output filename to keep several predictions.
