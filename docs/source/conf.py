# Configuration file for the Sphinx documentation builder.
#
# For the full list of options see:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------

project = "Redshift-Classifier (Optical)"
author = (
    "Milind Sarkar, Maria Giovanna Dainotti, Nikita S. Khatiya, Dhruv S. Bal, "
    "Malgorzata Bogdan, Ye Li, Agnieszka Pollo, Dieter H. Hartmann, Bing Zhang, "
    "Nissim Fraija, J. Xavier Prochaska & contributors"
)
copyright = "2025, " + author

# The full version, including alpha/beta/rc tags
release = "1.0.0"


# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx_rtd_theme",
    "myst_parser",
    "sphinx.ext.mathjax",
    "sphinx_copybutton",
]

myst_enable_extensions = [
    "dollarmath",
    "amsmath",
    "colon_fence",
]

# add anchors to all headings up to level 5
myst_heading_anchors = 5

# exclude line numbers and the prompt from copied code
copybutton_exclude = ".linenos, .gp"

templates_path = ["_templates"]
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]
html_css_files = [
    "css/custom.css",
]
