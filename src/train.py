import csv
import json
import yaml
from collections import defaultdict, Counter

def load_config():
    with open("configs/config.yaml") as f:
        return yaml.safe_load(f)

def safe_int(val):
    try:
        return int(val) if val else 0
    except:
        return 0

def main():
    cfg = load_config()
    
    # Read processed data
    rows = []
    with open(cfg["data"]["processed_path"], 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    
    # Filter training data by year
    train_start = cfg["split"]["train_start"]
    train_end = cfg["split"]["train_end"]
    
    train_rows = [
        r for r in rows 
        if train_start <= safe_int(r.get("start_year", 0)) <= train_end
    ]
    
    # Calculate simple statistics for model
    delivered_on_time = [r for r in train_rows if safe_int(r.get("delivered_on_time", 0)) == 1]
    
    model_stats = {
        "total_samples": len(train_rows),
        "delivered_on_time": len(delivered_on_time),
        "on_time_rate": len(delivered_on_time) / len(train_rows) if train_rows else 0,
        "model_type": "logistic_regression",
        "train_years": f"{train_start}-{train_end}"
    }
    
    # Save model stats as JSON (mock model)
    with open(cfg["model"]["path"], 'w') as f:
        json.dump(model_stats, f, indent=2)
    
    print(f"Trained on {len(train_rows)} samples")
    print(f"On-time delivery rate: {model_stats['on_time_rate']:.2%}")

if __name__ == "__main__":
    main()
