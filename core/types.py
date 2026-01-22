from dataclasses import dataclass
from typing import Dict, List
import pandas as pd

@dataclass
class SchemaInfo:
    columns: Dict[str, str]
    missing_values: Dict[str, int]
    row_count: int

@dataclass
class DataArtifact:
    dataframe: pd.DataFrame
    schema: SchemaInfo
    warnings: List[str]
