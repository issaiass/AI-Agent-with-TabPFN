# AI Agents with TabPFN

<details open>
<summary><b>Brief Review</b></summary>

This project contains three Jupyter notebooks that demonstrate TabPFN on public tabular datasets. Each notebook downloads its data, prepares features, fits a model, and evaluates predictions on held-out observations.

The examples include:

- **Classification:** predict smoking status from health measurements.
- **Regression:** predict concrete compressive strength from mixture ingredients and curing age.
- **Time-series forecasting:** predict monthly temperatures using calendar features and previous readings.

The project tree:

```text
tabfpn/
├── docs/imgs/                 # Notebook plots used in this README
├── src/notebooks/
│   ├── classification.ipynb
│   ├── regression.ipynb
│   └── time_series.ipynb
├── .env.example               # TabPFN token template
├── pyproject.toml             # Project dependencies
└── uv.lock                    # Locked dependency versions
```

**Notes:**

- The notebooks download public Kaggle datasets into `src/data`. A Kaggle account and API credentials are required.
- Remote TabPFN inference requires network access and authentication.
- PyTorch is configured to use a CUDA 12.1 package index. Installation and GPU availability depend on your platform.

</details>

<details open>
<summary><b>Using the TabPFN Examples</b></summary>

1. Install Python 3.12 or newer and [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. From the `tabfpn` project directory, install the dependencies:

   ```sh
   uv sync
   ```

3. Authenticate with TabPFN. Copy [.env.example](.env.example) to `.env` and set `TABPFN_TOKEN` to a token from the [Prior Labs platform](https://platform.priorlabs.ai/account/api-keys). Alternatively, use the interactive login described in the notebooks. Keep your token private.
4. Configure your Kaggle API credentials using the instructions in a notebook's **Before you start** section. Keep the credentials private.
5. Start Jupyter from the project directory:

   ```sh
   uv run jupyter lab
   ```

6. Open one of the following notebooks and run its cells in order:
   - [Classification](src/notebooks/classification.ipynb): inspect health measurements, fit a classifier, and evaluate its labels and probabilities.
   - [Regression](src/notebooks/regression.ipynb): inspect concrete mixtures, fit a regressor, and measure error in MPa.
   - [Time series](src/notebooks/time_series.ipynb): prepare monthly temperatures and compare an elapsed-time baseline with a calendar-and-lag model.

</details>

<details open>
<summary><b>Notebook Details</b></summary>

### Classification: smoking status

The [classification notebook](src/notebooks/classification.ipynb) downloads the [body signals of smoking dataset](https://www.kaggle.com/datasets/kukuroo3/body-signal-of-smoking). It removes the identifier from the input features, fits `TabPFNClassifier`, and evaluates held-out predictions using accuracy and ROC AUC. The observations are not medical advice or proof of causation.

### Regression: concrete strength

The [regression notebook](src/notebooks/regression.ipynb) uses the [concrete compressive strength dataset](https://www.kaggle.com/datasets/maajdl/yeh-concret-data), which contains 1,030 measured mixtures. It separates the strength target from the ingredient and curing-age features, then evaluates `TabPFNRegressor` using MAE and RMSE in MPa.

### Time-series forecasting: monthly temperature

The [time-series notebook](src/notebooks/time_series.ipynb) uses the [Brazilian cities temperature dataset](https://www.kaggle.com/datasets/volpatto/temperature-timeseries-for-some-brazilian-cities). It reshapes the Belem station data into monthly observations, handles the source's missing-value marker, and trains on observations through 2009. Held-out months from 2010 onward compare an elapsed-time baseline with calendar, lag, and rolling-summary features. Earlier held-out readings can provide lag features for later forecasts.

</details>

<details open>
<summary><b>Results</b></summary>

The plots below are saved notebook outputs. Run the notebooks to explore the data and reproduce the evaluations.

### Classification: smoking status

![Plots exploring the smoking-status dataset](docs/imgs/classification-dataset.png)

*Exploration of the smoking-status dataset.*

### Regression: concrete strength

![Plots exploring the concrete-strength dataset](docs/imgs/regression-dataset.png)

*Exploration of the concrete-strength dataset.*

### Forecasting: monthly temperature

![Monthly temperature forecast using calendar and lag features](docs/imgs/temperature-forecast.png)

*The calendar-and-lag forecast and held-out temperature observations.*

### Benchmarks

These values are saved outputs from individual notebook runs, not a standardized comparison across datasets. Results can vary with the data split, model version, and execution environment. See each notebook for its methodology.

| Notebook | Dataset / approach | Metric | Recorded result |
| --- | --- | --- | --- |
| [Classification](src/notebooks/classification.ipynb) | Smoking status, TabPFN classifier | Accuracy / ROC AUC | 0.844 / 0.930 |
| [Regression](src/notebooks/regression.ipynb) | Concrete strength, TabPFN regressor | MAE / RMSE | 2.082 / 3.637 MPa |
| [Time series](src/notebooks/time_series.ipynb) | Elapsed-time baseline | RMSE | 0.49 °C |
| [Time series](src/notebooks/time_series.ipynb) | Calendar and lag mean forecast | RMSE | 0.33 °C |

</details>

<details open>
<summary><b>Known Issues</b></summary>

- Dataset downloads require configured Kaggle credentials and access to the listed datasets. Check the error returned by the notebook if a download fails.
- Predictions and request timings can vary between runs and environments. The forecasting notebook evaluates historical held-out months; it does not predict beyond the dataset.

</details>

<details open>
<summary><strong>Future Work</strong></summary>

**Possible additions to this project:**

- [ ] Compare the examples with additional baselines and document reproducible evaluation settings.
- [ ] Expand forecasting evaluation to additional periods or datasets.
- [ ] Add tests and documentation for notebook execution across platforms.
- [ ] Classification, regression, and time-series examples.

These are suggested improvements, not committed milestones.

</details>

<details open>
<summary><b>Contributing</b></summary>

Your contributions are always welcome! Please feel free to fork and modify the content but remember to finally do a pull request.

</details>

<details open>
<summary> :iphone: <b>Having Problems?</b></summary>

<p align="center">

[<img src="https://img.shields.io/badge/linkedin-%230077B5.svg?&style=for-the-badge&logo=linkedin&logoColor=white" />](https://www.linkedin.com/in/riawa)
[<img src="https://img.shields.io/badge/telegram-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" />](https://t.me/issaiass)
[<img src="https://img.shields.io/badge/instagram-%23E4405F.svg?&style=for-the-badge&logo=instagram&logoColor=white" />](https://www.instagram.com/daqsyspty/)
[<img src="https://img.shields.io/badge/twitter-%231DA1F2.svg?&style=for-the-badge&logo=twitter&logoColor=white" />](https://twitter.com/daqsyspty)
[<img src="https://img.shields.io/badge/facebook-%233b5998.svg?&style=for-the-badge&logo=facebook&logoColor=white%22" />](https://www.facebook.com/daqsyspty)
[<img src="https://img.shields.io/badge/linkedin-%230077B5.svg?&style=for-the-badge&logo=linkedin&logoColor=white" />](https://www.linkedin.com/in/riawe)
[<img src="https://img.shields.io/badge/tiktok-%23000000.svg?&style=for-the-badge&logo=tiktok&logoColor=white" />](https://www.linkedin.com/in/riawe)
[<img src="https://img.shields.io/badge/whatsapp-%23075e54.svg?&style=for-the-badge&logo=whatsapp&logoColor=white" />](https://wa.me/50766168542?text=Hello%20Rangel)
[<img src="https://img.shields.io/badge/hotmail-%23ffbb00.svg?&style=for-the-badge&logo=hotmail&logoColor=white" />](mailto:issaiass@hotmail.com)
[<img src="https://img.shields.io/badge/gmail-%23D14836.svg?&style=for-the-badge&logo=gmail&logoColor=white" />](mailto:riawalles@gmail.com)

</p>

</details>

<details open>
<summary><b>License</b></summary>
<p align="center">
<img src="https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/by-sa.svg" />
</p>
</details>
