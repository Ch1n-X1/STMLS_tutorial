STMLS tutorials
===============

Generate a virtual section between two measured sections. Each example selects parameters by cross-validation, fits the flanking pair and predicts cell locations, gene expression and cell types.

.. image:: _static/preoptic.png
   :width: 100%
   :alt: Gda expression at −60 µm and +40 µm flanking the virtual section at −10 µm.

.. rst-class:: map-note

   *Gda* expression in the mouse preoptic region. STMLS predicts the middle section at −10 µm. All three panels use the same color scale.

.. container:: tutorial-grid

   .. container:: lesson

      **Planar section**

      :doc:`MERFISH · Mouse preoptic region <notebooks/00_mouse_preoptic>`

      Five input sections, three validation folds and 5,338 predicted cells at a fixed depth.

   .. container:: lesson

      **3D slab**

      :doc:`Deep-STARmap · Mouse brain <notebooks/01_mouse_brain>`

      Seven input slabs, five validation folds and 9,912 predicted cells with local depth variation.

To run either example, :doc:`install STMLS <install>` and open the notebook in JupyterLab. The :doc:`input data <inputs>` are included.

.. toctree::
   :maxdepth: 1
   :hidden:
   :caption: Getting started

   Install and run <install>
   Input data and credits <inputs>
   Citation and licenses <citation>

.. toctree::
   :maxdepth: 1
   :hidden:
   :caption: Tutorials

   MERFISH · Planar section <notebooks/00_mouse_preoptic>
   Deep-STARmap · 3D slab <notebooks/01_mouse_brain>

.. toctree::
   :maxdepth: 1
   :hidden:
   :caption: Code

   STMLS on GitHub <https://github.com/Ch1n-X1/STMLS>
   Tutorial notebooks <https://github.com/Ch1n-X1/STMLS_tutorial/tree/main/notebooks>
