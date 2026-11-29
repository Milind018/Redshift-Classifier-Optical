```{attention}
All the `.Rmd` and `.R` files in the `scripts/primary` and `scripts/ancilliary` folders must be copied into the directory that contains `app.py` before you run the web app.
```

# Getting Started

Redshift-Classifier (Optical) is written in R. Its web app is written in Python with [Streamlit](https://streamlit.io/).

## Installation

You will need:
* **R** (version >= 4.3), preferably with RStudio
* **Python** (version >= 3.11)

1. Clone the repository from GitHub, or download it as a `.zip` file:
```
git clone https://github.com/Milind018/Redshift-Classifier-Optical.git
```

2. Install the required R packages by opening and running `scripts/ancilliary/Package_install.Rmd` in RStudio. Alternatively, install the packages listed in `packages.txt` with `install.packages()` in R, using `https://cran.r-project.org` as the repository.

3. Install the Python libraries **Streamlit**, **Pandas**, and **Pillow**:
```
pip install -r requirements.txt
```

4. Copy the R scripts next to `app.py`:
```
cp scripts/primary/* scripts/ancilliary/* .
```

```{note}
`app.py` calls R through the macOS path `/Library/Frameworks/R.framework/Resources/bin/Rscript`. On Linux or Windows, edit the `command = [...]` line in `run_r_script()` in `app.py` to use `"Rscript"` instead (the alternative line is already included there as a comment).
```
