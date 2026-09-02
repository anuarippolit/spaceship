# Spaceship Titanic Prediction API

## Goal

This repo provides a FastAPI application for predicting whether a passenger was transported in the Spaceship Titanic competition. It includes exploratory data analysis, feature engineering, model training, evaluation, and a REST API for inference.

## Dataset

The project uses the **Spaceship Titanic** dataset from Kaggle.

[Kaggle Dataset](https://www.kaggle.com/competitions/spaceship-titanic/data)

Download the competition files and place them in the `data/` folder:

```text
data/
├── train.csv
├── test.csv
└── submission.csv
```

- `train.csv` – used for training and validation.
- `test.csv` – used for generating competition predictions.
- `submission.csv` – generated prediction file.

## Exploratory Data Analysis

The analysis is available in `notebook/eda.ipynb` and includes:

- missing value analysis
- feature distributions
- categorical feature exploration
- spending behavior
- passenger demographics
- correlations between features

## Feature Engineering

The preprocessing pipeline creates additional features before training:

- Total spending from all service expenses
- No-spending indicator
- Log-transformed spending features
- Cabin decomposition into Deck, Cabin Number, and Side
- Passenger group extraction from `PassengerId`
- Group size
- Surname extraction from `Name`
- Family size
- Missing value handling inside the preprocessing pipeline

## Models

Three models were evaluated using **5-fold cross-validation**.

| Model | Accuracy |
|-------|---------:|
| Logistic Regression | 0.7677 |
| LightGBM | 0.8052 |
| CatBoost | 0.8102 |

The final model is a **soft-voting ensemble** of tuned CatBoost and LightGBM models.

**Final ensemble accuracy:** **0.8121**

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/healthz/liveness` | Check if the API is running |
| GET | `/healthz/readiness` | Check if the model is loaded |
| POST | `/predict` | Predict whether a passenger was transported |

### Example Request

```json
{
  "PassengerId": "0013_01",
  "HomePlanet": "Europa",
  "CryoSleep": true,
  "Cabin": "B/0/P",
  "Destination": "TRAPPIST-1e",
  "Age": 27,
  "VIP": false,
  "Name": "Nelis Henty"
}
```

### Example Response

```json
{
  "PassengerId": "0144_03",
  "Transported": true,
  "Probability": 0.8981
}
```

## Running the Project

Build and start the API with Docker.

```bash
docker compose up --build
```

The API will be available at:

- `http://localhost:8000/docs` – Swagger UI

## Project Structure

```text
.
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── services/
│   └── main.py
├── data/
│   ├── train.csv
│   ├── test.csv
│   └── submission.csv
├── models/
│   └── final_model.pkl
├── notebook/
│   ├── eda.ipynb
│   └── exp.ipynb
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

### Folder Description

- `app/` – FastAPI application, prediction service, and API endpoints.
- `data/` – Kaggle dataset files.
- `models/` – saved trained model.
- `notebook/eda.ipynb` – exploratory data analysis.
- `notebook/exp.ipynb` – feature engineering, model training, evaluation, and submission generation.
- `Dockerfile` and `docker-compose.yml` – containerized deployment.