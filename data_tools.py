import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def load_dataset(path):
    return pd.read_csv(path)


def dataset_summary(df):
    return df.describe(include="all")


def column_names(df):
    return df.columns.tolist()


def detect_column_types(df):
    numeric_cols = df.select_dtypes(include=["int64", "float64", "int32", "float32"]).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()
    return numeric_cols, categorical_cols


def missing_values(df):
    return df.isnull().sum()


def extract_column_from_query(query, available_columns):
    q = query.lower()
    for col in available_columns:
        if col.lower() in q:
            return col
    return None


def create_histogram(df, column):
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found in dataset.")

    if df[column].isnull().all():
        raise ValueError(f"Column '{column}' contains only missing values.")

    plt.figure(figsize=(8, 5))
    sns.histplot(df[column].dropna(), kde=True)
    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.tight_layout()

    filename = f"{column}_hist.png"
    plt.savefig(filename)
    plt.close()

    return filename


def create_bar_chart(df, column):
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found in dataset.")

    if df[column].isnull().all():
        raise ValueError(f"Column '{column}' contains only missing values.")

    plt.figure(figsize=(8, 5))
    sns.countplot(x=df[column])
    plt.title(f"Count of {column}")
    plt.xticks(rotation=45)
    plt.tight_layout()

    filename = f"{column}_bar.png"
    plt.savefig(filename)
    plt.close()

    return filename


def correlation_analysis(df):
    numeric_df = df.select_dtypes(include=["int64", "float64", "int32", "float32"])

    if numeric_df.empty:
        return "No numeric columns available for correlation analysis."

    return numeric_df.corr(numeric_only=True)


def generate_basic_insights(df, numeric_cols, categorical_cols):
    insights = []

    missing = df.isnull().sum()
    for col, val in missing.items():
        if val > 0:
            insights.append(f"{col} has {val} missing values.")

    for col in numeric_cols:
        if df[col].dropna().empty:
            continue

        mean = df[col].mean()
        median = df[col].median()
        insights.append(f"{col} has mean {round(mean, 2)} and median {round(median, 2)}.")

    for col in categorical_cols:
        if df[col].dropna().empty:
            continue

        top = df[col].value_counts().idxmax()
        insights.append(f"The most common value in {col} is {top}.")

    if not insights:
        insights.append("No major insights could be generated from the dataset.")

    return insights