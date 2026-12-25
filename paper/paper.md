---
title: 'BioMorphX: A Cross-Scale Python SDK for Mechano-Genomics, Biomaterial Engineering, and Biomedical Modeling'
tags:
  - Python
  - biomedical engineering
  - mechanobiology
  - biomaterials
  - bioprinting
  - pharmacokinetics
  - medical imaging
authors:
  - name: Boddu Saran
    orcid: 0009-0006-4010-050X
    corresponding: true
    affiliation: 1
  # Add any Runtime-Slayers co-authors below:
  # - name: Co-Author Name
  #   orcid: 0000-0000-0000-0000
  #   affiliation: 1
affiliations:
  - name: Amrita School of Artificial Intelligence, Amrita Vishwa Vidyapeetham, Coimbatore, India
    index: 1
date: 25 December 2026
bibliography: paper.bib
---

# Summary

`BioMorphX` (`biomorphx`) is an open-source Python SDK designed to bridge isolated computational scales in biomedical engineering—spanning single-molecule mechano-genomics, viscoelastic biomaterial design, 3D auxetic bioprinting, junction-preserving microscopy image filtering, and clinical critical-care modeling. Through its Omni-Scale Morpho-Mechanical Transduction (OMMT) architecture, `BioMorphX` consolidates multi-physics workflows into unit-checked, one-line Python APIs and a command-line interface (`biomorphx`), accompanied by hard physiological boundary checks (`ClinicalBoundsError`), finite-sample split conformal prediction intervals, and SHA-256 `SafetyCertificate` audit trails.

# Statement of need

Computational biomedical research frequently suffers from domain fragmentation. Sequence analysis libraries such as Biopython [@cock2009biopython] treat nucleic acids and proteins as static character strings without modeling mechanical unfolding or supercoiling torque. General-purpose image processing packages such as `scikit-image` [@vanderwalt2014scikit] rely on isotropic diffusion or Hessian-based filters that can erode multi-way vascular and trabecular junctions. Similarly, bioprinting slicers rarely couple non-Newtonian nozzle wall shear stress with live-cell viability auditing, and clinical monitoring tools often lack integrated mechanical power or pharmacokinetic safety guardrails.

`BioMorphX` addresses this gap by providing a unified, lightweight Python package (dependent only on NumPy and SciPy, with optional Matplotlib visualization) for researchers, bioengineers, and educators who need reproducible, cross-scale biomedical modeling without assembling ad-hoc scripts across incompatible ecosystems.

# Key Functionality

`BioMorphX` is organized into six core submodules:

- **`biomorphx.seqmech`**: Implements Marko-Siggia/Bustamante Worm-Like Chain (WLC) force-extension modeling, Bell-Evans unfolding kinetics, cryptic mechanotransduction motif scanning (`RGD`, `PHSRN`, `IKVAV`, `GPQGIAGQ`), and torque-coupled CRISPR guide RNA design combining SantaLucia nearest-neighbor thermodynamics [@santalucia1998unified] with DNA supercoiling.
- **`biomorphx.biomaterials`**: Provides a 12-tissue native rheology atlas, Fractional Zener auxetic hydrogel modeling, and autocatalytic scaffold degradation ODEs with local pore pH necrosis alerts.
- **`biomorphx.nanofab`**: Generates parametric re-entrant auxetic 3D bioprinter `.gcode` toolpaths and watertight `.stl` meshes while auditing Herschel-Bulkley wall shear stress and predicted live-cell viability, alongside microfluidic lipid nanoparticle (LNP) simulation.
- **`biomorphx.imaging`**: Implements the 4-stage Mechano-Beltrami Stress-Percolation (MBSP) PDE filter for junction-preserving microscopy enhancement, coupled with automated nematic order parameter ($S$), branching node density, and Euler characteristic ($\chi$) morphometry.
- **`biomorphx.clinical`**: Computes Gattinoni mechanical power of ventilation [@gattinoni2016ventilator], Berlin ARDS staging, and Sawchuk-Zaske renal-adjusted intermittent IV pharmacokinetic dosing with acute kidney injury (AKI) guardrails.
- **`biomorphx.safety`**: Enforces physiological survival bounds, distribution-free split conformal prediction intervals, and cryptographic SHA-256 execution certificates.

![BioMorphX 6-panel verification showcase spanning WLC force spectroscopy, auxetic hydrogel fibrosis suppression, scaffold degradation, nozzle shear viability, MBSP nematic morphometry, and renal vancomycin PK/PD corridors.](../examples/biomorphx_sdk_showcase.png)

# Verification and Availability

`BioMorphX` is distributed on PyPI (`pip install biomorphx`) and GitHub under the MIT license, with automated multi-OS CI testing across Python 3.9–3.13, a 15-test verification suite (`tests/test_biomorphx.py`), and a built-in CLI (`biomorphx self-test`).

# Acknowledgements

The authors thank the Runtime-Slayers team at Amrita School of Artificial Intelligence, Amrita Vishwa Vidyapeetham, Coimbatore, for their contributions to testing and documentation.

# References
