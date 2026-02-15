import csv
import yaml
from datetime import datetime

def load_config():
    with open("configs/config.yaml") as f:
        return yaml.safe_load(f)

def parse_date(date_str):
    """Parse date in DD-MM-YYYY format."""
    return datetime.strptime(date_str, "%d-%m-%Y")

def main():
    cfg = load_config()
    
    # Read CSV
    rows = []
    with open(cfg["data"]["raw_path"], 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    
    # Process data
    processed_rows = []
    headers = list(rows[0].keys()) if rows else []
    
    # Add new columns
    if "start_year" not in headers:
        headers.append("start_year")
    if "planned_duration_days" not in headers:
        headers.append("planned_duration_days")
    
    for row in rows:
        # Parse dates
        try:
            start_date = parse_date(row["start_date"])
            planned_end_date = parse_date(row["planned_end_date"])
            
            # Add computed fields
            row["start_year"] = str(start_date.year)
            row["planned_duration_days"] = str((planned_end_date - start_date).days)
        except Exception as e:
            print(f"Error processing row: {e}")
            row["start_year"] = "0"
            row["planned_duration_days"] = "0"
        
        processed_rows.append(row)
    
    # Write processed CSV
    with open(cfg["data"]["processed_path"], 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(processed_rows)
    
    print(f"Processed {len(processed_rows)} rows")

if __name__ == "__main__":
    main()
