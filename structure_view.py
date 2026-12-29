"""3D view of a structure, shared by the prediction page and the viewer page."""
import py3Dmol
import streamlit.components.v1 as components

STYLES = ['cartoon', 'stick', 'sphere', 'line']
COLOR_SCHEMES = ['spectrum', 'chain', 'element', 'residue']

AMINO_ACIDS = [
    'ALA', 'ARG', 'ASN', 'ASP', 'CYS', 'GLN', 'GLU', 'GLY', 'HIS', 'ILE',
    'LEU', 'LYS', 'MET', 'PHE', 'PRO', 'SER', 'THR', 'TRP', 'TYR', 'VAL', 'MSE',
]
# 3Dmol.js has no colors for DNA residue names, so they are set here together with RNA
NUCLEOTIDE_COLORS = {
    'DA': '#e06666', 'A': '#e06666',
    'DG': '#6aa84f', 'G': '#6aa84f',
    'DC': '#3d85c6', 'C': '#3d85c6',
    'DT': '#f1c232', 'U': '#f1c232',
}


def color_settings(color):
    """Return the 3Dmol.js color settings for one of COLOR_SCHEMES"""
    if color == 'chain':
        return {'colorscheme': 'chain'}
    if color == 'element':
        return {'colorscheme': 'default'}
    if color == 'residue':
        return {'colorscheme': 'amino'}
    return {'color': 'spectrum'}


def render_mol(cif_content, style='cartoon', color='spectrum', surface=False,
               sidechains=False, hetero=True, hydrogens=False, height=600):
    """Create the 3D view. It is as wide as the space it is shown in."""
    viewer = py3Dmol.view(width='100%', height=height)
    viewer.addModel(cif_content, 'cif')

    options = {'radius': 0.5} if style == 'sphere' else {}
    viewer.setStyle({}, {style: {**options, **color_settings(color)}})
    if color == 'residue':
        nucleotides = {'colorscheme': {'prop': 'resn', 'map': NUCLEOTIDE_COLORS}}
        viewer.setStyle({'resn': list(NUCLEOTIDE_COLORS)}, {style: {**options, **nucleotides}})

    if sidechains:
        viewer.addStyle(
            {'resn': AMINO_ACIDS, 'not': {'atom': ['N', 'C', 'O']}},
            {'stick': {'radius': 0.15, **color_settings(color)}},
        )

    # Water and ligands are not part of the cartoon, so they get their own style
    if not hetero:
        viewer.setStyle({'hetflag': True}, {})
    elif style == 'cartoon':
        viewer.setStyle({'hetflag': True}, {'stick': {}, 'sphere': {'scale': 0.25}})

    if not hydrogens:
        viewer.setStyle({'elem': 'H'}, {})

    if surface:
        visible = {}
        if not hetero:
            visible['hetflag'] = False
        if not hydrogens:
            visible['not'] = {'elem': 'H'}
        viewer.addSurface(py3Dmol.VDW, {'opacity': 0.7, 'color': 'white'}, visible)

    viewer.setBackgroundColor('white')
    viewer.zoomTo()
    return viewer


def show_mol(viewer, height=600):
    """Show the 3D view in the app"""
    components.html(viewer._make_html(), height=height)
