from setuptools import setup, find_packages
import glob

# Read the README file for the long description
with open("README.rst", "r") as fh:
    long_description = fh.read()

# Read the requirements from the requirements.txt file
with open("requirements.txt") as f:
    install_requires = f.read().splitlines()

# Setup configuration
setup(
    name='Entomological Label Information Extraction',
    version='1.1',
    description='Package for specimen label information extraction and processing',
    packages=find_packages(),  # Automatically find packages in your project
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "License :: OSI Approved :: GNU General Public License v2 or later (GPLv2+)",
        "Operating System :: OS Independent",
    ],
    scripts=[script for script in glob.glob("scripts/*/*.py") if "__init__" not in script],
    long_description=long_description,
    long_description_content_type="text/markdown",
    platforms=['any'],
    install_requires=install_requires,  # Use the requirements from requirements.txt
)