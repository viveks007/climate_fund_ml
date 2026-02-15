import csv
import yaml

def load_config():
    with open("configs/config.yaml") as f:
        return yaml.safe_load(f)

def safe_float(val):
    """Safely convert to float."""
    try:
        return float(val) if val else 0
    except:
        return 0

def main():
    cfg = load_config()
    
    # Read processed CSV
    rows = []
    headers = []
    with open(cfg["data"]["processed_path"], 'r') as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        for row in reader:
            rows.append(row)
    
    # Add new feature columns
    if "cost_per_day" not in headers:
        headers.append("cost_per_day")
    if "risk_outcome_ratio" not in headers:
        headers.append("risk_outcome_ratio")
    
    # Calculate features
    for row in rows:
        cost_usd = safe_float(row.get("cost_usd", 0))
        planned_duration = safe_float(row.get("planned_duration_days", 1))
        baseline_risk = safe_float(row.get("baseline_risk_score", 0))
        achieved_outcome = safe_float(row.get("achieved_outcome_score", 0))
        
        # Feature engineering
        row["cost_per_day"] = str(cost_usd / (planned_duration + 1)) if planned_duration >= 0 else "0"
        row["risk_outcome_ratio"] = str(baseline_risk / (achieved_outcome + 1))
    
    # Write enhanced CSV
    with open(cfg["data"]["processed_path"], 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    
    print(f"Engineered features for {len(rows)} rows")

if __name__ == "__main__":
    main()
