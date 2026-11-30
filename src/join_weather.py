from pathlib import Path
import pandas as pd

FLIGHTS = Path("data/processed/den_flights_2025.csv")
WEATHER = Path("data/raw/den_weather_2025.csv")
OUT = Path("data/processed/den_flights_weather_2025.csv")

# flights: build a scheduled departure timestamp from FlightDate + CRSDepTime (hhmm)
fl = pd.read_csv(FLIGHTS)
hhmm = fl["CRSDepTime"].astype(int).replace(2400, 2359).astype(str).str.zfill(4)
fl["sched_dep"] = pd.to_datetime(fl["FlightDate"] + " " + hhmm, format="%Y-%m-%d %H%M")

# weather: "M" means missing; T in precip means trace
wx = pd.read_csv(WEATHER, na_values=["M"])
wx["valid"] = pd.to_datetime(wx["valid"])
wx["p01i"] = pd.to_numeric(wx["p01i"].replace("T", 0.001))
wx = wx.drop(columns=["station", "snowdepth"])
wx = wx.add_prefix("wx_").rename(columns={"wx_valid": "wx_time"})

# latest reading at or before scheduled departure, no older than 2 hours
fl = fl.sort_values("sched_dep")
wx = wx.sort_values("wx_time")
df = pd.merge_asof(fl, wx, left_on="sched_dep", right_on="wx_time",
                   direction="backward", tolerance=pd.Timedelta("2h"))

print(f"Rows: {len(df):,}")
print(f"Flights with no weather match: {df['wx_time'].isna().sum():,}")
print("\nMissing per weather column:")
print(df.filter(like="wx_").isna().sum())

df.to_csv(OUT, index=False)
print(f"\nSaved to {OUT}")