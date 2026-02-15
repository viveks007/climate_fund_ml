import sys
print("Python version:", sys.version)
print("\nTrying to import pandas...")
try:
    import pandas as pd
    print("SUCCESS: pandas imported")
    print("Pandas version:", pd.__version__)
except Exception as e:
    print("FAILED:", e)
    import traceback
    traceback.print_exc()
