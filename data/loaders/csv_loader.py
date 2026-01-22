import pandas as pd

def load_csv(file) -> pd.DataFrame:
    try:
        df = pd.read_csv(file)
        return df
    except Exception as e:
        raise ValueError(f"Failed to load CSV: {e}")
