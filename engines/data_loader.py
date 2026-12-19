from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"

def load_data():
    sales = pd.read_csv(DATA / "sales.csv")
    production = pd.read_csv(DATA / "production.csv")
    env = pd.read_csv(DATA / "environmental_sensors.csv", parse_dates=["timestamp"])
    return sales, production, env
