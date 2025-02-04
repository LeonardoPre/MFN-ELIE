# Configuration file for the Sphinx documentation builder.
# For the full list of built-in configuration values, see:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import sys
import os

# -- Project information -----------------------------------------------------
project = "ELIE"
copyright = "2023, Margot Belot, Olha Svezhentseva, Leonardo Preuss"
author = "Margot Belot, Olha Svezhentseva, Leonardo Preuss"
release = "1.0.0"

# -- General configuration ---------------------------------------------------
extensions = [
    "sphinx.ext.todo",
    "sphinx.ext.viewcode",
    "sphinx.ext.autodoc",
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# Ensure _static exists to avoid warnings
html_static_path = ["_static"]
html_logo = "_static/logo.png"  # Ensure the file exists

# -- Options for HTML output -------------------------------------------------
html_theme = "cloud"

# Mock imports for external dependencies
autodoc_mock_imports = ["google.cloud"]

# Ensure the correct module path for autodoc
sys.path.insert(0, os.path.abspath(".."))