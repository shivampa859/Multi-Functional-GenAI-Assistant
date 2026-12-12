
import os
import uuid
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from core.config import PROCESSED_FOLDER, create_directories


def create_output_directory():
    create_directories()
    os.makedirs(PROCESSED_FOLDER, exist_ok=True)
    return PROCESSED_FOLDER


def generate_histogram(df, column):
    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError("Histogram requires a numerical column.")

    output_dir = create_output_directory()
    file_path = os.path.join(
        output_dir, f"histogram_{uuid.uuid4().hex}.png"
    )

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(df[column].dropna(), bins=20, edgecolor="black")
    ax.set_title(f"Distribution of {column}")
    ax.set_xlabel(column)
    ax.set_ylabel("Frequency")
    fig.tight_layout()
    fig.savefig(file_path, dpi=150)
    plt.close(fig)

    return file_path


def generate_bar_chart(df, column, top_n=10):
    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    if top_n < 1:
        raise ValueError("top_n must be greater than zero.")

    value_counts = df[column].value_counts().head(top_n)

    if value_counts.empty:
        raise ValueError("No data available to generate the bar chart.")

    output_dir = create_output_directory()
    file_path = os.path.join(
        output_dir, f"bar_chart_{uuid.uuid4().hex}.png"
    )

    fig, ax = plt.subplots(figsize=(10, 5))
    value_counts.plot(kind="bar", ax=ax)
    ax.set_title(f"Top {top_n} Values in {column}")
    ax.set_xlabel(column)
    ax.set_ylabel("Count")
    fig.tight_layout()
    fig.savefig(file_path, dpi=150)
    plt.close(fig)

    return file_path


def generate_correlation_heatmap(df):
    numerical_df = df.select_dtypes(include="number")

    if numerical_df.shape[1] < 2:
        raise ValueError(
            "At least two numerical columns are required for a correlation heatmap."
        )

    correlation = numerical_df.corr()

    output_dir = create_output_directory()
    file_path = os.path.join(
        output_dir, f"correlation_{uuid.uuid4().hex}.png"
    )

    fig, ax = plt.subplots(figsize=(10, 7))
    image = ax.imshow(correlation, cmap="coolwarm", aspect="auto")

    ax.set_xticks(range(len(correlation.columns)))
    ax.set_yticks(range(len(correlation.columns)))
    ax.set_xticklabels(correlation.columns, rotation=45, ha="right")
    ax.set_yticklabels(correlation.columns)

    fig.colorbar(image, ax=ax, label="Correlation")
    ax.set_title("Correlation Heatmap")
    fig.tight_layout()
    fig.savefig(file_path, dpi=150)
    plt.close(fig)

    return file_path


def generate_box_plot(df, column):
    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError("Box plot requires a numerical column.")

    output_dir = create_output_directory()
    file_path = os.path.join(
        output_dir, f"box_plot_{uuid.uuid4().hex}.png"
    )

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.boxplot(df[column].dropna())
    ax.set_title(f"Box Plot of {column}")
    ax.set_ylabel(column)
    fig.tight_layout()
    fig.savefig(file_path, dpi=150)
    plt.close(fig)

    return file_path


def generate_all_charts(df):
    if df is None or df.empty:
        raise ValueError("Dataset cannot be empty.")

    generated_charts = {}

    numerical_columns = df.select_dtypes(include="number").columns.tolist()
    categorical_columns = df.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    if numerical_columns:
        generated_charts["histogram"] = generate_histogram(
            df, numerical_columns[0]
        )
        generated_charts["box_plot"] = generate_box_plot(
            df, numerical_columns[0]
        )

    if categorical_columns:
        generated_charts["bar_chart"] = generate_bar_chart(
            df, categorical_columns[0]
        )

    if len(numerical_columns) >= 2:
        generated_charts["correlation_heatmap"] = (
            generate_correlation_heatmap(df)
        )

    return generated_charts
