import sys
import os
sys.path.insert(0, 'src')

from data_prep import main as data_prep_main
from feature_engineering import main as feature_engineering_main
from train import main as train_main
from evaluate import main as evaluate_main
from predict import main as predict_main

print("="*60)
print("CLIMATE FUND ML PIPELINE")
print("="*60)

try:
    print("\n[1/5] Preparing data...")
    data_prep_main()
    print("✓ Data prepared\n")
    
    print("[2/5] Engineering features...")
    feature_engineering_main()
    print("✓ Features engineered\n")
    
    print("[3/5] Training model...")
    train_main()
    print("✓ Model trained\n")
    
    print("[4/5] Evaluating model...")
    evaluate_main()
    print("✓ Model evaluated\n")
    
    print("[5/5] Making predictions...")
    predict_main()
    print("✓ Predictions complete\n")
    
    print("="*60)
    print("✓ PIPELINE COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\nOutput files:")
    print("  - reports/metrics.json")
    print("  - reports/predictions.csv")
    
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
