# Protein Structure Viewer 🧬

Predict protein structures with [Protenix](https://github.com/bytedance/Protenix) and explore them in 3D, in a Streamlit app.

![Demo: a predicted protein bound to DNA, rotating in cartoon and stick style](protein-viewer-demo.gif)

The demo shows `7r6r_sample_3.cif` from this repository, a Protenix prediction of a protein with two DNA strands.

## What it does

**Prediction page** (`app.py`)
- Upload a Protenix input file (JSON) and start the prediction from the browser
- Follow the Protenix output while it runs
- See the predicted structure in 3D and download the result files

**Viewer page** (`pages/cif_viewer.py`)
- Upload a CIF file, or load the example, and rotate or zoom the structure in 3D
- Switch between cartoon, stick, sphere and line style
- Color by position in the chain (spectrum), chain, element or residue
- Show or hide the molecular surface, side chains, water and ligands, and hydrogen atoms
- See details from the file and count chains, residues and atoms

## Run it

```bash
git clone https://github.com/AyushSinghRawat-hub/Protein_Structure_cif.git
cd Protein_Structure_cif
pip install -r requirements.txt
streamlit run app.py
```

Open **cif viewer** in the sidebar and click **Load example structure (7R6R)** to try it. The viewer doesn't need Protenix.

To run predictions, Protenix 0.5.5 or newer must be installed on the same machine: `pip install protenix`.

The app has no login, so don't put the prediction page on a public server without adding one.
