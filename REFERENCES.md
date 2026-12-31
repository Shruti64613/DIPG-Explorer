
# DIPG Explorer - References and Acknowledgements

This document records the scientific literature, anatomical
datasets and computational resources associated with the
development of DIPG Explorer.


## Scientific References

The following resources support the scientific
concepts presented in DIPG Explorer.

### DIPG and Brain Anatomy

National Cancer Institute (NCI).
Diffuse Intrinsic Pontine Glioma (DIPG).

https://www.cancer.gov/types/brain/patient/diffuse-intrinsic-pontine-glioma

Supports the explanation of DIPG, the location
of the pons and the role of the brainstem.

### DIPG and Molecular Classification

National Cancer Institute (NCI).
Childhood Astrocytomas and Other Gliomas Treatment (PDQ).

https://www.cancer.gov/types/brain/hp/child-astrocytoma-glioma-treatment-pdq

Supports the distinction between DIPG and
diffuse midline glioma, H3 K27-altered.

### DNA and Histone Proteins

National Human Genome Research Institute (NHGRI).
Histone.

https://www.genome.gov/genetics-glossary/histone

Supports the explanation of DNA packaging,
histone proteins and gene regulation.

### H3 K27M and Histone Methylation

Structural basis of histone H3K27 trimethylation
by an active polycomb repressive complex 2.

Science (2015), 350(6258), aac4383.

https://doi.org/10.1126/science.aac4383

Supports the molecular explanation of H3K27
trimethylation and the inhibitory effect of H3 K27M.

### Epigenetics and Gene Regulation

Wiles, E.T. and Selker, E.U. (2017).
H3K27 methylation: a promiscuous repressive
chromatin mark.

https://pmc.ncbi.nlm.nih.gov/articles/PMC5447479/

Supports the explanation of histone methylation
and its role in regulating gene activity.

All online resources accessed on 31 December 2026.




## Anatomical Data

### FreeSurfer fsaverage5

The interactive 3D brain visualisation uses the
fsaverage5 reference cortical surface dataset,
accessed through Nilearn version 0.14.1.

Files used:

- pial_left.gii.gz
- pial_right.gii.gz

Dataset documentation:
https://nilearn.github.io/0.11.0/modules/description/fsaverage5.html

### MNI ICBM152 Reference MRI Template

The MRI visualisation uses a reference anatomical
template rather than individual patient data.

File used:

- mni_icbm152_t1_tal_nlin_sym_09a_converted.nii.gz

Supporting scientific reference:

Fonov et al. (2011). Unbiased average age-appropriate
atlases for pediatric studies. NeuroImage, 54(1),
313-327.

https://doi.org/10.1016/j.neuroimage.2010.07.033

### Data Reuse

The anatomical datasets are accessed through the
locally installed Nilearn package.

Original dataset files and generated anatomical
HTML visualisations are intended to be excluded
from the GitHub repository.

Dataset reuse conditions and original citations
remain under review before public release.

The MIT licence applies to the original DIPG
Explorer code, not third-party anatomical datasets.

Users obtain the required anatomical data through
their own installation of Nilearn.

Third-party data remain subject to their original
licensing and attribution requirements.

Original MRI atlas documentation:
https://www.bic.mni.mcgill.ca/ServicesAtlases/ICBM152NLin2009

Nilearn dataset documentation:
https://nilearn.github.io/stable/modules/datasets.html


## Computational Resources

- Python: https://www.python.org/
- Plotly: https://plotly.com/python/
- NumPy: https://numpy.org/
- Nilearn: https://nilearn.github.io/
- Visual Studio Code: https://code.visualstudio.com/

## Development Acknowledgements

AI-assisted development was used to support programming,
debugging, learning and documentation.

## Reference Status

Scientific references and dataset acknowledgements are
currently being reviewed in preparation for public release.
