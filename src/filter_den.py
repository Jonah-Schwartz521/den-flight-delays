from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
OUT = Path("data/processed/den_flights_2025.csv")

COLS = [
    "FlightDate", "Month", "DayofMonth", "DayOfWeek",
    "Reporting_Airline", "Origin", "Dest",
    "CRSDepTime", "CRSArrTime", "CRSElapsedTime", "Distance",
    "DepDel15", "Cancelled", "Diverted",
]

frames = []
for f in sorted(RAW.glob("bts_2025_*.csv")):
    df = pd.read_csv(f, usecols=COLS, low_memory=False)
    df = df[df["Origin"] == "DEN"]
    print(f"{f.name}: {len(df):,} DEN flights")
    frames.append(df)

den = pd.concat(frames, ignore_index=True)
print(f"\nTotal: {len(den):,}")
print(f"Cancelled: {int(den['Cancelled'].sum()):,}")
print(f"Diverted:  {int(den['Diverted'].sum()):,}")
print(f"Missing DepDel15: {den['DepDel15'].isna().sum():,}")

OUT.parent.mkdir(parents=True, exist_ok=True)
den.to_csv(OUT, index=False)
print(f"Saved to {OUT}")