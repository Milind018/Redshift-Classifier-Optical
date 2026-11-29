```{toctree}
:maxdepth: 2
:hidden:

self
About_ORC
Getting_Started
Using_ORC
```

# Home

```{attention}
If you run into issues while using Redshift-Classifier (Optical), please contact us! We will be happy to help.
```

***

Redshift-Classifier (Optical) is an ensemble machine learning (ML) framework and web app that classifies long gamma-ray bursts (GRBs) with optical plateau emission as high-redshift or low-redshift, for a redshift cutoff chosen by the user. It is trained on 171 long GRBs with measured redshifts and optical plateaus, observed by *Swift* UVOT and ground-based telescopes, and uses prompt-emission, X-ray absorption, and optical plateau properties as features.

The framework is built to identify quickly whether a newly detected GRB is likely to be at high redshift, so that spectroscopic and near-infrared follow-up can be prioritized. It combines outlier removal with an M-estimator, imputation of missing data with MICE, feature selection with LASSO, and an ensemble of many classification algorithms combined with SuperLearner.

It complements the [Redshift-Classifier (X-ray)](https://redshift-classifier.readthedocs.io/en/latest/), which uses X-ray plateau properties instead.


## First steps with Redshift-Classifier (Optical)
0. For a short introduction to the main features, see [About](./About_ORC.md).
:::{tip}
For the full description of the method and its results, please refer to [Sarkar et al. (2025)](https://arxiv.org/abs/2512.13038).
:::
1. Follow the installation instructions in [Getting Started](./Getting_Started.md).
2. See [Usage](./Using_ORC.md) for how to run the web app and what each option does.
