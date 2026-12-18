<<<<<<< HEAD
from pathlib import Path
import pandas as pd

raw_dir = Path("data/raw")
csv_files = sorted(raw_dir.glob("*.csv"))

print(f"Total CSV files found: {len(csv_files)}\n")

for f in csv_files:
    print("=" * 60)
    print(f"FILE: {f.name}")
    df = pd.read_csv(f, nrows=3)
    print(f"  -> {df.shape[1]} columns")
=======
from pathlib import Path
import pandas as pd

raw_dir = Path("data/raw")
csv_files = sorted(raw_dir.glob("*.csv"))

print(f"Total CSV files found: {len(csv_files)}\n")

for f in csv_files:
    print("=" * 60)
    print(f"FILE: {f.name}")
    df = pd.read_csv(f, nrows=3)
    print(f"  -> {df.shape[1]} columns")
>>>>>>> c46c3dd26cdc4b3abbee13816617c987e53bc16b
    print(f"     Columns: {list(df.columns)}")