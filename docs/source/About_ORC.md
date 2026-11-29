# About

## Why was Redshift-Classifier (Optical) developed?
Gamma-ray bursts (GRBs) can be detected out to very high redshifts, which makes them valuable probes of the early Universe. Their afterglows fade quickly, however, and spectroscopic redshifts are measured for only a minority of the GRBs detected by *Swift*, because rapid optical and near-infrared follow-up is often unavailable. A tool that can tell, soon after a GRB is detected, whether it is likely to be at high redshift helps decide where follow-up time is best spent.

Optical data pose a different problem from X-ray data. Optical follow-up comes from heterogeneous ground-based telescopes, is affected by dust extinction and chromatic afterglow behavior, and is therefore more incomplete than X-ray follow-up. Redshift-Classifier (Optical) was developed for this regime: it is trained on GRBs selected by the presence of an optical plateau, and it is designed to work with incomplete optical data.

:::{admonition} Redshift-Classifier (Optical) feature summary
:class: note

1. It classifies GRBs as high- or low-redshift for a user-defined redshift cutoff.

    * It produces a scatter matrix plot of the input dataset.

    * It can remove outliers with an M-estimator (robust regression). It plots the weights the M-estimator assigns to each GRB and a scatter matrix plot marking the outliers.

    * It selects the most informative features with the Least Absolute Shrinkage and Selection Operator (LASSO), and plots the weight LASSO assigns to each feature.

    * It can impute missing data with Multiple Imputation by Chained Equations (MICE). It plots the pattern of missing data, a scatter matrix plot of the imputed data, and histograms comparing the imputed and original values.

2. It trains an ensemble of classification algorithms with SuperLearner, using 10-fold cross-validation repeated 100 times.

    * It plots the weight SuperLearner assigns to each algorithm.

    * It reports the confusion matrix (true-positive and true-negative rates) for the training and test sets.

    * It plots Receiver Operating Characteristic (ROC) curves with the Area Under the Curve (AUC) for each algorithm and for the combined SuperLearner model, as well as precision-recall and accuracy plots.
:::

Don't hesitate to contact us if you would like help or advice in using Redshift-Classifier (Optical)!


## Publications
Redshift-Classifier (Optical) was introduced in [Sarkar et al. (2025)](https://arxiv.org/abs/2512.13038). The version of the software used in that work is archived on Zenodo: [doi:10.5281/zenodo.24662674](https://doi.org/10.5281/zenodo.24662674).


## Attribution

Please cite the publication below, and the software archive, if you make use of Redshift-Classifier (Optical) or some of the code herein.

``` tex
@misc{sarkar2025redshiftclassificationoptical,
      title={Redshift Classification of Optical Gamma-Ray Bursts using Supervised Learning},
      author={Milind Sarkar and Maria Giovanna Dainotti and Nikita S. Khatiya and Dhruv S. Bal and Malgorzata Bogdan and Ye Li and Agnieszka Pollo and Dieter H. Hartmann and Bing Zhang and Nissim Fraija and J. Xavier Prochaska},
      year={2025},
      eprint={2512.13038},
      archivePrefix={arXiv},
      primaryClass={astro-ph.HE},
      url={https://arxiv.org/abs/2512.13038},
}

@misc{sarkar_zenodo_24662674,
      title={Redshift Classification of Optical Gamma-Ray Bursts using Supervised Learning},
      author={Milind Sarkar and Maria Giovanna Dainotti and Nikita S. Khatiya and Dhruv S. Bal and Malgorzata Bogdan and Ye Li and Agnieszka Pollo and Dieter H. Hartmann and Bing Zhang and Nissim Fraija and J. Xavier Prochaska},
      year={2026},
      version={v1.0.0},
      publisher={Zenodo},
      doi={10.5281/zenodo.24662674},
      url={https://doi.org/10.5281/zenodo.24662674},
}
```


## Getting Help/Contributing

If you have a question, please send an e-mail to the
`mariagiovannadainotti@xxxxx.it` yahoo address.

If you have spotted a bug in the code or documentation, or you want to
propose a new feature, please feel free to open an issue or a pull request
on [GitHub](https://github.com/Milind018/Redshift-Classifier-Optical).
