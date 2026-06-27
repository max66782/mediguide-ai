from pathlib import Path
import pandas as pd

SOURCE_DIR = Path("datasets/sources")

for file in SOURCE_DIR.glob("*.csv"):
    df = pd.read_csv(file)

    print("=" * 80)
    print(file.name)
    print("Shape:", df.shape)
    print("Columns:", len(df.columns))
    print(df.columns.tolist()[:10])