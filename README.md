# Predicting Flight Delays at Denver International Airport

Can you tell whether a flight out of DEN will leave late, using only what's known before it pushes back? This project trains a neural network on every 2025 departure from Denver, joined with hourly airport weather, to find out.

**Live site:** https://jonah-schwartz521.github.io/den-flight-delays/

## Results

| Model | ROC-AUC | Delays caught (recall) | Precision on delays | Accuracy |
|---|---|---|---|---|
| Logistic regression (baseline) | 0.70 | 65% | 38% | 64% |
| **MLP neural network** | **0.76** | **65%** | **45%** | **71%** |

The strongest predictor is departure hour, because delays build up as the day goes on. Airline, month, humidity and temperature come next.

## Data

- **Flights:** [BTS On-Time Performance](https://www.transtats.bts.gov/), Jan–Dec 2025, filtered to the 317,686 departures from DEN
- **Weather:** [Iowa Environmental Mesonet](https://mesonet.agron.iastate.edu/request/download.phtml), hourly ASOS observations at DEN, Denver local time
- **Target:** `DepDel15`, which is 1 if the flight left 15 or more minutes late (25.5% of flights)

Raw data isn't committed because it's about 3 GB.

## Approach

1. Filter the BTS data to Denver departures, and keep only information known before departure to avoid leakage.
2. Join each flight to the latest weather reading at or before its scheduled departure.
3. Feature engineering: drop cancelled flights, fill missing weather values based on what a blank means, log-transform skewed columns, encode hour as sine and cosine, one-hot encode categories, and scale using the training set only.
4. Train a Keras MLP (128 → 64 → 1, dropout, class weights, early stopping) and compare it with logistic regression.

## Reproduce

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

1. Download the 12 monthly 2025 BTS files and the DEN 2025 hourly weather file into `data/raw/`.
2. Rename them to `bts_2025_01.csv` … `bts_2025_12.csv` and `den_weather_2025.csv`.
3. Run:
   ```bash
   python src/filter_den.py
   python src/join_weather.py
   ```
4. Run `notebooks/01_feature_engineering.ipynb`, then `notebooks/02_model.ipynb`.

## Structure

```
data/        raw and processed data (gitignored)
src/         filtering and weather join scripts
notebooks/   feature engineering and modeling
figures/     charts from the notebooks
docs/        portfolio site (GitHub Pages)
```

---
Built by Jonah Schwartz for INFO 4604 Applied Machine Learning at CU Boulder.
Hero photo by Doni Rath on Unsplash.