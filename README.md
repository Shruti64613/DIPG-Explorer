
# DIPG Explorer

Exploring childhood brain tumour biology through interactive
computational visualisations.

Developed by Shruti Burra | December 2026

## About the Project

DIPG Explorer is an interactive educational project designed
to help people understand the science behind Diffuse Intrinsic
Pontine Glioma (DIPG), a childhood brain tumour.

The project takes users on a journey from human brain anatomy
to the molecular changes associated with DIPG, using interactive
visualisations and explanations in everyday language.

## My Motivation

As a final-year Natural Sciences student studying astronomy,
with an interest in computational cancer research, I wanted
to explore how the programming skills developed throughout
my degree could be applied to cancer biology.

My particular interest in childhood brain tumours inspired
me to create a project that combines programming, biological
science and scientific communication.

I wanted to make complex scientific concepts more accessible
to people who may not have a scientific or medical background.


## Project Features

DIPG Explorer contains six interactive sections, designed
to guide users from basic brain anatomy to the molecular
changes associated with DIPG.

### 1. Explore the Human Brain

An interactive 3D visualisation of the cerebral hemispheres.
Users can rotate, zoom in and explore the surface of the brain.

### 2. Where Does DIPG Develop?

An interactive MRI view using a reference brain scan to
help users understand where the pons is located and why
this region is important when learning about DIPG.

### 3. Inside Our Cells

An interactive illustration showing how DNA wraps around
proteins called histones. This introduces users to how
DNA is organised inside our cells.

### 4. One Small Change

A visual comparison between a normal histone H3 protein
sequence and the H3 K27M mutation.

Users can switch between the two sequences and choose
between beginner-friendly and scientific explanations.

### 5. Why Does This Change Matter?

An interactive illustration introducing histone methylation
and how the H3 K27M mutation can disrupt the normal
regulation of gene activity.

### 6. Our Science Word Library

A searchable library containing 22 scientific words and
their definitions in everyday language.

This allows users to look up unfamiliar scientific terms
while exploring the project.


## Technologies Used

DIPG Explorer was developed using a combination of programming
languages, visualisation tools and scientific data formats.

| Technology | Purpose |
| --- | --- |
| Python | Main programming language used to develop the project. |
| Plotly | Creating interactive 2D and 3D scientific visualisations. |
| NumPy | Used during the initial development of 3D visualisations. |
| Nilearn | Providing access to reference brain anatomy and MRI data. |
| HTML | Creating the structure of the science word library. |
| CSS | Designing the appearance, colours and layout of the library. |
| JavaScript | Making the science word library searchable and interactive. |
| VS Code | Writing, testing and debugging the code. |

### Scientific Data Formats

The project also explores two scientific data formats:

- GIFTI: Used to store brain surface geometry for the
  interactive 3D brain visualisation.

- NIfTI: Used to store medical imaging data for the
  MRI visualisation.

Python was used to read and process these files before
displaying the information through interactive visualisations.



## Getting Started

DIPG Explorer was developed and tested using Python 3.12
on Windows through Visual Studio Code.

### Installation

Download or clone the DIPG Explorer repository and open
the project folder in Visual Studio Code.

Open a PowerShell terminal and create a virtual environment:

```powershell
python -m venv .venv
```

Install the required Python packages:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The required reference anatomical datasets are accessed
through the installed Nilearn package.

### Running the Project

Run the following command in the terminal:

```powershell
.\.venv\Scripts\python.exe launch.py
```

The main navigation menu will appear in the terminal.

### Navigation Menu

1. Explore the human brain
2. Where does DIPG develop?
3. Inside our cells
4. One small change
5. Why does this change matter?
6. Our science word library
7. Exit

Enter the number corresponding to the section you
would like to explore.

The selected interactive visualisation will open
in your web browser.

### Reproducibility Testing

On 31 December 2026, the required Python packages
were successfully installed in a separate virtual
environment.

The interactive modules were tested using this
environment to check that the project could run
independently of its original development environment.

Testing was conducted on Windows using Python 3.12.
Compatibility with other operating systems has not
yet been verified.



### Running the Project

Once the required Python packages and reference datasets
are available, open the DIPG Explorer project folder
in Visual Studio Code.

Open the terminal and run:

```bash
python launch.py
```

The main navigation menu will appear in the terminal.

### Navigation Menu

1. Explore the human brain
2. Where does DIPG develop?
3. Inside our cells
4. One small change
5. Why does this change matter?
6. Our science word library
7. Exit

Enter the number corresponding to the section you
would like to explore.

The selected interactive visualisation will open
in your web browser.

### Installation Status

The project currently works within its original
development environment.

Full installation instructions, package requirements
and reference dataset information are being prepared
to support reproducibility on other computers.


## Development Journey

DIPG Explorer was developed gradually during December 2026.
Rather than building the entire project at once, I divided
the development process into smaller stages.

### Stage 1 - Exploring 3D Visualisations

The project began with a simple interactive 3D sphere.
This allowed me to explore how Python could be used to
create visualisations that users could rotate and interact with.

I initially explored PyVista, but encountered compatibility
issues caused by Windows application security restrictions.
This led me to explore Plotly as an alternative.

### Stage 2 - Brain Anatomy and Medical Imaging

The next stage involved working with reference brain
anatomy and MRI data.

I explored how GIFTI and NIfTI files could be read using
Python and how their contents could be displayed through
interactive visualisations.

This introduced me to scientific data formats outside
my usual area of astronomy.

### Stage 3 - Exploring Molecular Biology

I then began developing educational visualisations of DNA,
histones and the H3 K27M mutation.

The aim was to break down complex biological concepts into
smaller, interactive explanations that could be understood
by people without a scientific background.

### Stage 4 - Histone Methylation

The project was extended to introduce histone methylation
and explain how the H3 K27M mutation can affect the
regulation of gene activity.

Interactive buttons were introduced to allow users to
compare different molecular states.

### Stage 5 - Integration and Accessibility

The individual visualisations were connected through
a central navigation menu.

I also developed a searchable science word library to
help users understand unfamiliar scientific terminology.

Throughout development, I considered the readability of
the text, colour choices, layout and simplicity of the
scientific explanations.

### Development Support

AI-assisted coding was used throughout the project to
support learning, code development, debugging and
documentation.

I tested the visualisations, made design decisions and
worked through technical challenges during development.


## Scientific Limitations

DIPG Explorer has been developed as an educational project
rather than a clinical or diagnostic tool.

The purpose of the project is to introduce scientific
concepts through interactive visualisations and accessible
explanations.

### Brain Anatomy and MRI

The brain visualisations use reference anatomical data
rather than individual patient data.

The 3D brain visualisation represents the cerebral
hemispheres and does not include every structure of
the human brain.

The MRI visualisation is intended to introduce users
to the location of the pons. It does not show an actual
DIPG tumour.

### Molecular Visualisations

The DNA, histone and methylation visualisations are
simplified educational illustrations rather than
experimentally determined molecular structures.

They are designed to help users understand basic
biological concepts and do not represent the full
complexity of the molecular processes involved in DIPG.

### Medical Information

DIPG Explorer is not intended to diagnose, predict
or recommend treatment for any medical condition.

The project should not be used as a replacement for
professional medical advice or clinical research.


## Licence

The original DIPG Explorer code is released under
the MIT Licence.

See the [LICENSE](LICENSE) file for further information.

Third-party anatomical datasets remain subject to
their original licensing and attribution requirements.

Original anatomical datasets and generated anatomical
HTML visualisations are excluded from the repository.

Further dataset information is available in
[REFERENCES.md](REFERENCES.md).



## Project Status

Version 1.0 - Educational prototype

Development period: 21-31 December 2026.

All six interactive modules have been implemented
and tested locally.

Initial scientific content review, visualisation
refinement and fresh environment testing have
been completed.

Further independent scientific review, accessibility
testing and cross-platform testing may improve
future versions.

Final dataset reuse checks are pending before
public release.



## References and Acknowledgements

Scientific references, anatomical dataset information
and computational resources are documented in a
separate reference file.

[View References and Acknowledgements](REFERENCES.md)

## Project Status

Version 1.0 - Educational prototype

Development began in December 2026.

The main interactive features have been implemented.
Final scientific review, reproducibility testing and
publication preparation are currently in progress.
