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
    "sphinx_rtd_theme",  # Ensure the extension is loaded
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# -- HTML output configuration -----------------------------------------------
html_theme = "sphinx_rtd_theme"
html_theme_path = [sphinx_rtd_theme.get_html_theme_path()]

# Fix for "style is undefined" error
html_style = "css/theme.css"

# Force autodoc to include all members
autodoc_default_options = {
    "members": True,
    "undoc-members": True,
    "show-inheritance": True,
}

# Ensure static assets like logo are included
html_static_path = ["_static"]
html_logo = os.path.abspath("_static/logo.png")

# -- Options for intersphinx -------------------------------------------------
intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "sphinx": ("https://www.sphinx-doc.org/en/master/", None),
}

# Ensure _static/css/theme.css exists
css_directory = os.path.abspath("_static/css")
css_file = os.path.join(css_directory, "theme.css")

if not os.path.exists(css_directory):
    os.makedirs(css_directory)

if not os.path.exists(css_file):
    with open(css_file, "w") as f:
        f.write("/* Custom CSS can be added here */")