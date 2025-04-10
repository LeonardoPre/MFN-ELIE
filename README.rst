Collection Mining - Entomological Label Information Extraction
==============================================================

*A Python package for the Berlin Natural History Museum*

.. contents ::

Introduction
------------
This package integrates a range of AI models and functional modules, designed to facilitate the detection, classification, rotation, OCR, and clustering of entomology specimen labels. 
It serves as the foundational framework for the initial steps of information extraction, working in conjunction with the python-mfnb clustering package, which handles clustering in subsequent stages.


Features
--------
- **AI Models Integration:** Three specialized TensorFlow classifiers for various label styles.
- **Text Extraction:** Modules for label classification, image preprocessing, and OCR postprocessing.
- **Versatility:** Compatible with both Tesseract and Google Vision API.
- **Efficiency:** Streamlines entomology label digitalisation, saving time and resources.

For more detailed insights into the methodology, please refer to the forthcoming paper: `Margot Belot et al. (in preparation), A Semi-Automated Pipeline for High Throughput Information Extraction of Insect Specimen Labels`_

Or see our `documentation`_.

.. _Margot Belot et al. (in preparation), A Semi-Automated Pipeline for High Throughput Information Extraction of Insect Specimen Labels: https://biss.pensoft.net/article/112466/
.. _documentation: https://python-label-processing.readthedocs.io/en/latest/index.html

Installation
------------
1. Create a python environment with python 3.10 (e.g. with conda). On newer python versions some of the dependencies might not work.
   This can be done with conda like this:

   ``conda create --name ELIE python=3.10``

2. Clone the repository:

   ``https://github.com/MfN-Berlin/label_processing.git``

3. Navigate to the repository directory:

   ``cd <path to python-label_processing-main>``
   
4. Install with pip, which will automatically fetch the requirements.

   ``pip install .``

5. If it is intended to use Tesseract, it needs to be installed. This can be done via a package manager:
   
   on ubuntu/debian:

   ``sudo apt install tesseract-ocr``

   or on Mac OS:
   
   ``brew install tesseract``


Input preparation
-----------------
The modules are best to be performed on **JPEG images** of labels from entomology databases such as:
   
   - `AntWeb`_
   - `Bees&Bytes`_
   - `Atlas of Living Australia`_

In terms of data acquisition, the following **standards** are recommended to optimize the outputs:

- Standardized, uniform picture quality (macro photography, .jpg format, 300 DPI resolution).
- Clearly separated labels without overlapping.
- Horizontal text alignment.
- Exclusion of specimens in the picture.
- Consistent label placement and orientation across pictures.
- Preferably black background, but white is acceptable.

.. _AntWeb: https://www.antweb.org/
.. _Bees&Bytes: https://www.zooniverse.org/projects/mfnberlin/bees-and-bytes  
.. _Atlas of Living Australia: https://www.ala.org.au/


Setting up Google Cloud Vision API and getting credentials
----------------------------------------------------------
- In order to use the Google Cloud Vision API you need to create a Google account and set it up for Vision.
- How to setup your Google Cloud Vision is explained `on the website`_.
- You need to retrieve your credentials json (everything is explained in the provided link).
- The credentials json file should then be provided as an input in the `vision.py` script.


Installing Tessearct for MacOS
--------------------------------
Informations about Tessearct can be found `here`_ or `this website`_.
To install Tessearct with Homebrew, first install `it`_ and follow the `steps`_.

.. _on the website: https://cloud.google.com/vision/docs/setup
.. _here: https://pypi.org/project/pytesseract/
.. _this website: https://tesseract-ocr.github.io/tessdoc/Installation.html
.. _it: https://brew.sh/
.. _steps: https://formulae.brew.sh/formula/tesseract


Installing zbar for MacOS and Linux
-----------------------------------
To use the more powerful QR-Code reading function of zbar additional dependencies
have to be installed (only for Mac OS and Linux. On Windows they come with the 
Python DLLs) These can be installed via the command line with the following
commands:

Mac OS:

``brew install zbar``

Linux:

``sudo apt-get install libzbar0``


Executing the pipeline with Docker Compose
------------------------------------------
The root directory contains Dockerfiles for building images of each script. 
A Docker Compose file in the root directory orchestrates these images, running them sequentially with a shared volume.

There are two Docker Compose configurations available:

- **Multi-label**: Runs all modules.
- **Single-label**: Runs all modules except label detection.

**How to Run**

Navigate to the project's root directory and use the following command:

Linux: ``docker compose -f <docker compose yaml file> up --build``

MacOS: ``docker-compose -f <docker compose yaml file> up --build``

Currently, the data directory is used as a shared volume.


Contacts
--------

Margot Belot margot.belot@mfn.berlin

Leonardo Preuss preuss.leonardo@mfn.berlin
