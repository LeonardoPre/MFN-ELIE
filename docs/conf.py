# Configuration file for the Sphinx documentation builder.
# For the full list of built-in configuration values, see:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys
import sphinx_rtd_theme  # Ensure this is imported

sys.path.insert(0, os.path.abspath("../label_evaluation"))
sys.path.insert(0, os.path.abspath("../label_postprocessing"))
sys.path.insert(0, os.path.abspath("../label_processing"))

# Mock missing dependencies to prevent import errors
autodoc_mock_imports = ["flask_login", "plotly", "numpy", "pandas"]
html_theme = "sphinx_rtd_theme"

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

html_static_path = ["_static"]
html_logo = os.path.abspath("_static/logo.png")

# -- Options for HTML output -------------------------------------------------
html_theme = "sphinx_rtd_theme"
html_theme_path = [sphinx_rtd_theme.get_html_theme_path()]

# Mock imports for external dependencies
autodoc_mock_imports = ["google.cloud"]

# Ensure the correct module path for autodoc
sys.path.insert(0, os.path.abspath(".."))