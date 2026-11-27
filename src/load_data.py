import sqlite3
import pandas as pd
from pathlib import Path

data_dir = Path("data")
conn = sqlite3.connect("data/olist.db")

for csv_file in data_dir.glob("*.csv"):
    table_name = csv_file.stem.replace("olist_", "").replace("_dataset", "")
    df = pd.read_csv(csv_file)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    print(f"Loaded {table_name}: {len(df)} rows")

conn.close()