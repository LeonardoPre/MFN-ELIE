import os
import sys
import sphinx_rtd_theme

# Ensure Sphinx can find the project files
sys.path.insert(0, os.path.abspath(".."))
sys.path.insert(0, os.path.abspath("../label_evaluation"))
sys.path.insert(0, os.path.abspath("../label_postprocessing"))
sys.path.insert(0, os.path.abspath("../label_processing"))

# Mock missing dependencies to prevent import errors
autodoc_mock_imports = ["flask_login", "google.cloud"]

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
    "sphinx.ext.napoleon",  # Enables Google & NumPy-style docstrings
    "sphinx.ext.githubpages",  # GitHub Pages support
    "sphinx.ext.mathjax",  # Math support
    "sphinx.ext.intersphinx",  # External linking support
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

extensions = [
    "sphinx_rtd_theme",  # Ensure the extension is loaded
]

html_theme = "sphinx_rtd_theme"
html_theme_path = [sphinx_rtd_theme.get_html_theme_path()]

html_context = {
    "style": "css/theme.css",  # Force the style variable
}

# Force autodoc to include all members
autodoc_default_options = {
    "members": True,
    "undoc-members": True,
    "show-inheritance": True,
}

# Ensure static assets like logo are included
html_static_path = ["_static"]
html_logo = os.path.abspath("_static/logo.png")