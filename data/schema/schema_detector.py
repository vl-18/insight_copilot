import pandas as pd
from core.types import SchemaInfo

def detect_schema(df: pd.DataFrame) -> SchemaInfo:
    columns = {col: str(dtype) for col, dtype in df.dtypes.items()}
    missing_values = df.isnull().sum().to_dict()
    row_count = len(df)

    return SchemaInfo(
        columns=columns,
        missing_values=missing_values,
        row_count=row_count
    )
