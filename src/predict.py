import csv
import json
import yaml

def load_config():
    with open("configs/config.yaml") as f:
        return yaml.safe_load(f)

def safe_float(val):
    try:
        return float(val) if val else 0.5
    except:
        return 0.5

def main():
    cfg = load_config()
    
    # Read model stats
    with open(cfg["model"]["path"], 'r') as f:
        model_stats = json.load(f)
    
    # Read processed data
    rows = []
    with open(cfg["data"]["processed_path"], 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    
    # Make predictions
    predictions = []
    for row in rows:
        project_id = row.get("project_id", "")
        
        # Simple prediction based on cost and risk
        cost_per_day = safe_float(row.get("cost_per_day", 0))
        risk_ratio = safe_float(row.get("risk_outcome_ratio", 1))
        
        # Mock prediction model
        confidence = model_stats.get("on_time_rate", 0.7)
        if cost_per_day > 1000:
            confidence *= 1.1
        if risk_ratio > 0.5:
            confidence *= 0.9
        
        confidence = min(1.0, max(0.0, confidence))
        predictions.append({"project_id": project_id, "delivery_confidence": confidence})
    
    # Save predictions
    with open("reports/predictions.csv", 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["project_id", "delivery_confidence"])
        writer.writeheader()
        writer.writerows(predictions)
    
    print(f"Generated predictions for {len(predictions)} projects")

if __name__ == "__main__":
    main()
