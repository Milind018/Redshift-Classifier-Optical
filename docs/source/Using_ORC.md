# Usage
This page explains how to run the Redshift-Classifier (Optical) web app and what each of its options does.

After following [Getting Started](./Getting_Started.md), open a terminal in the directory that contains `app.py` and run:
```
streamlit run app.py
```
The web app then opens in your browser. The figure below shows its interface.

![Web app interface](./../../images/Classifier_home.png)


```{attention}
For a first test, use the raw optical data file ``OnlyLGRBs_data_171.csv`` from the [data](https://github.com/Milind018/Redshift-Classifier-Optical/tree/main/data) folder. It contains the 171 long GRBs with optical plateaus used in Sarkar et al. (2025). The other files in that folder are the intermediate datasets produced by the analysis, which you can use to test each script separately on your machine.
```

```{note}
The web app lets you tailor the classification to your needs. You can choose whether to remove outliers with the M-estimator, and with which weight cutoff; whether to impute missing values with MICE; and which redshift cutoff separates high-redshift from low-redshift GRBs.
```


## Working of the web app

1. Choose whether to use the M-estimator to remove outliers (``Use M-Estimator?``).

   a) If you select ``No``, no outliers are removed.

   b) If you select ``Yes``, choose the weight cutoff with the slider (default 0.65). GRBs to which the M-estimator assigns a weight below this cutoff are removed as outliers.

2. Choose whether to impute missing values with MICE (``Apply MICE with/without M-Estimator?``).

   a) If you select ``No``, only GRBs with all features measured are used (complete-case analysis).

   b) If you select ``Yes``, missing feature values are imputed with MICE.

3. Choose the redshift cutoff that separates high-redshift from low-redshift GRBs with the ``Choose Redshift Cutoff`` slider (2.0 to 4.0, default 3.0).

   ```{tip}
   In Sarkar et al. (2025), the best-performing configuration is the raw data with the M-estimator at a redshift cutoff of 2.0.
   ```

4. Upload your raw data file (``.csv`` or ``.txt``) in the same format as ``OnlyLGRBs_data_171.csv``, and press ``Submit``.

The app then runs the corresponding analysis in R and displays the results: the scatter matrix plots, the LASSO feature weights, the SuperLearner algorithm weights, the confusion matrices, and the ROC, AUC, precision-recall, and accuracy plots. All plots are also saved under ``CURRENT_ANALYSIS/Graphics/``.

The four combinations of options correspond to the four datasets analyzed in Sarkar et al. (2025):

| M-estimator | MICE | Scripts run |
|---|---|---|
| No | No | `data-XRAY-Classification_ON_RAW-WITHOUT-M-estimator.Rmd` |
| Yes | No | `M-estimator_XRAY_ON_RAW_DATA.Rmd`, then `data-XRAY-Classification_ON_RAW-WITH-M-estimator.Rmd` |
| No | Yes | `MICE-Imputation_RAW-without_M-estimator.Rmd`, then `data-XRAY-Classification_ON_MICE-RAW-WITHOUT-M-estimator.Rmd` |
| Yes | Yes | `M-estimator_XRAY_ON_RAW_DATA.Rmd`, `MICE-Imputation_RAW-with_M-estimator.Rmd`, then `data-XRAY-Classification_ON_MICE-RAW-WITH-M-estimator.Rmd` |


## References
* LASSO feature selection: [Tibshirani (1996)](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x) and the [glmnet package](https://cran.r-project.org/web/packages/glmnet/index.html).
* M-estimator: [here](https://www.statisticshowto.com/m-estimator/) and [here](https://ui.adsabs.harvard.edu/abs/2022FrASS...936215G/abstract).
* MICE: [van Buuren & Groothuis-Oudshoorn (2011)](https://doi.org/10.18637/jss.v045.i03) and the [mice package](https://cran.r-project.org/web/packages/mice/index.html).
* SuperLearner: [here](https://cran.r-project.org/web/packages/SuperLearner/vignettes/Guide-to-SuperLearner.html) and [here](https://cran.r-project.org/web/packages/SuperLearner/index.html).
* Cross-validation: [here](https://www.geeksforgeeks.org/cross-validation-machine-learning/).
* Confusion matrix, ROC, and AUC: [here](https://developers.google.com/machine-learning/crash-course/classification/roc-and-auc).
