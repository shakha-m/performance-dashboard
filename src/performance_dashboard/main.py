import pandas as pd


def main() -> None:
    df = pd.read_csv("data/kpi.csv")
    print(df.to_string())
