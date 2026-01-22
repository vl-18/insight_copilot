from data.loaders.csv_loader import load_csv
from data.schema.schema_detector import detect_schema
from core.types import DataArtifact

def run_ingestion_pipeline(file):
    df = load_csv(file)
    schema = detect_schema(df)

    warnings = []
    if df.empty:
        warnings.append("Dataset is empty")

    return DataArtifact(
        dataframe=df,
        schema=schema,
        warnings=warnings
    )
