
import os
import zipfile
import tempfile
import shutil
import pandas as pd
import numpy as np
from pathlib import Path


def load_dataset(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    extension = path.suffix.lower()

    if extension == ".csv":
        df = pd.read_csv(path)

    elif extension in [".xlsx", ".xls"]:
        df = pd.read_excel(path)

    else:
        raise ValueError(
            "Unsupported format. Upload a CSV or Excel file."
        )

    if df.empty:
        raise ValueError("The uploaded dataset is empty.")

    return df


def extract_zip_dataset(uploaded_file):
    """
    Extract CSV and Excel datasets from an uploaded ZIP file.
    Returns the extracted dataset paths and temporary directory.
    """

    temp_dir = tempfile.mkdtemp(prefix="report_dataset_")

    try:
        uploaded_file.seek(0)

        with zipfile.ZipFile(uploaded_file, "r") as zip_ref:

            total_size = 0
            dataset_files = []

            for info in zip_ref.infolist():

                if info.is_dir():
                    continue

                normalized_name = info.filename.replace("\\", "/")
                parts = Path(normalized_name).parts

                if (
                    "__MACOSX" in parts
                    or any(part.startswith(".") for part in parts)
                ):
                    continue

                target_path = os.path.realpath(
                    os.path.join(temp_dir, normalized_name)
                )

                if os.path.commonpath(
                    [os.path.realpath(temp_dir), target_path]
                ) != os.path.realpath(temp_dir):
                    raise ValueError(
                        "ZIP contains an unsafe file path."
                    )

                total_size += info.file_size

                if total_size > 200 * 1024 * 1024:
                    raise ValueError(
                        "Extracted ZIP contents exceed 200 MB."
                    )

                extension = Path(normalized_name).suffix.lower()

                if extension in [".csv", ".xlsx", ".xls"]:
                    dataset_files.append(info.filename)

            if not dataset_files:
                raise ValueError(
                    "No CSV or Excel datasets found inside the ZIP file."
                )

            for filename in dataset_files:
                zip_ref.extract(filename, temp_dir)

        extracted_files = [
            os.path.join(temp_dir, filename)
            for filename in dataset_files
        ]

        return extracted_files, temp_dir

    except Exception:
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise


def get_dataset_overview(df):

    if df is None or df.empty:
        raise ValueError("Dataset cannot be empty.")

    return {
        "total_rows": int(df.shape[0]),
        "total_columns": int(df.shape[1]),
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "memory_usage_mb": round(
            df.memory_usage(deep=True).sum() / (1024 * 1024), 2
        ),
        "sample_data": df.head(5).to_dict(orient="records")
    }


def clean_dataset(df):

    if df is None or df.empty:
        raise ValueError("Dataset cannot be empty.")

    cleaned_df = df.copy()

    cleaned_df.columns = (
        cleaned_df.columns.astype(str)
        .str.strip()
        .str.replace(r"\s+", "_", regex=True)
        .str.lower()
    )

    cleaned_df = cleaned_df.drop_duplicates()

    return cleaned_df


def get_missing_value_analysis(df):

    if df is None or df.empty:
        raise ValueError("Dataset cannot be empty.")

    missing_count = df.isnull().sum()
    missing_percentage = (missing_count / len(df)) * 100

    result = pd.DataFrame({
        "missing_count": missing_count,
        "missing_percentage": missing_percentage.round(2)
    })

    return result[
        result["missing_count"] > 0
    ].sort_values(
        by="missing_percentage",
        ascending=False
    )


def get_numerical_statistics(df):

    if df is None or df.empty:
        raise ValueError("Dataset cannot be empty.")

    numerical_df = df.select_dtypes(include=np.number)

    if numerical_df.empty:
        return pd.DataFrame()

    return numerical_df.describe().round(2)


def get_categorical_statistics(df):

    if df is None or df.empty:
        raise ValueError("Dataset cannot be empty.")

    categorical_columns = df.select_dtypes(
        include=["object", "category", "bool"]
    ).columns

    if len(categorical_columns) == 0:
        return pd.DataFrame()

    statistics = {}

    for column in categorical_columns:

        mode_values = df[column].mode()
        value_counts = df[column].value_counts()

        statistics[column] = {
            "unique_values": int(df[column].nunique()),
            "most_frequent_value": (
                str(mode_values.iloc[0])
                if not mode_values.empty else None
            ),
            "most_frequent_count": (
                int(value_counts.iloc[0])
                if not value_counts.empty else 0
            )
        }

    return pd.DataFrame(statistics).T


def get_correlation_analysis(df):

    if df is None or df.empty:
        raise ValueError("Dataset cannot be empty.")

    numerical_df = df.select_dtypes(include=np.number)

    if numerical_df.shape[1] < 2:
        return pd.DataFrame()

    return numerical_df.corr().round(2)


def generate_statistical_analysis(df):

    cleaned_df = clean_dataset(df)

    return {
        "missing_values": get_missing_value_analysis(cleaned_df),
        "numerical_statistics": get_numerical_statistics(cleaned_df),
        "categorical_statistics": get_categorical_statistics(cleaned_df),
        "correlation": get_correlation_analysis(cleaned_df)
    }


def analyze_dataset(file_path):

    df = load_dataset(file_path)

    cleaned_df = clean_dataset(df)

    overview = get_dataset_overview(cleaned_df)

    statistical_analysis = generate_statistical_analysis(cleaned_df)

    return {
        "original_data": df,
        "cleaned_data": cleaned_df,
        "dataset_overview": overview,
        "statistical_analysis": statistical_analysis
    }
