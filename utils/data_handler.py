import pandas as pd

def load_data(file):
    df = pd.read_csv(file)
    return df

def show_summary(df):
    rows, cols = df.shape
    return f"Dataset contains **{rows} rows** and **{cols} columns**."
