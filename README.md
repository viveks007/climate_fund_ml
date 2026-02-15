# Climate Fund ML

A machine learning pipeline for predicting climate project feasibility and delivery timelines.

## Project Structure

```
climate_fund_ml/
├── data/
│   ├── raw/                          # Raw project history data
│   │   └── project_history.csv
│   └── processed/                    # Processed and engineered features
│       └── features.csv
├── models/
│   └── feasibility_model.pkl         # Trained model
├── reports/
│   ├── metrics.json                  # Model evaluation metrics
│   └── predictions.csv               # Project predictions
├── configs/
│   └── config.yaml                   # Pipeline configuration
├── src/
│   ├── data_prep.py                  # Data preparation module
│   ├── feature_engineering.py        # Feature engineering
│   ├── train.py                      # Model training
│   ├── evaluate.py                   # Model evaluation
│   └── predict.py                    # Generate predictions
├── requirements.txt                  # Python dependencies
└── run_pipeline.py                   # Main pipeline script
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run the complete ML pipeline:

```bash
python run_pipeline.py
```

The pipeline will:
1. Prepare raw data
2. Engineer features
3. Train the model
4. Evaluate performance
5. Generate predictions

## Output

- **metrics.json** - Model performance metrics (accuracy, precision, recall, F1-score)
- **predictions.csv** - Delivery confidence predictions for all projects

## Configuration

Edit `configs/config.yaml` to customize:
- Data paths
- Model parameters
- Train/test split years

## Requirements

- Python 3.11+
- PyYAML 5.4.0+

## License

MIT
