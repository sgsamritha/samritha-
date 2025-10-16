import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler


def preprocess_df(df: pd.DataFrame, normalize_method: str = 'standard') -> pd.DataFrame:
    """Clean and preprocess a pandas DataFrame.

    Steps:
    - Drop duplicate rows
    - Handle missing values: numeric -> median, categorical -> mode
    - Fix data types by attempting to cast numeric-like columns
    - Normalize/standardize numeric features
    - Feature engineering: create hour_of_day if timestamp exists, and value_diff

    Returns cleaned DataFrame.
    """
    df = df.copy()

    # drop duplicates
    df = df.drop_duplicates()

    # attempt to parse timestamps
    for col in df.columns:
        if df[col].dtype == object:
            try:
                parsed = pd.to_datetime(df[col], errors='coerce')
                if parsed.notna().any():
                    df[col] = parsed
            except Exception:
                pass

    # handle missing values
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            median = df[col].median()
            df[col] = df[col].fillna(median)
        else:
            mode = df[col].mode()
            if not mode.empty:
                df[col] = df[col].fillna(mode.iloc[0])
            else:
                df[col] = df[col].fillna('')

    # type casting for numeric-like strings
    for col in df.columns:
        if df[col].dtype == object:
            # try int then float
            try:
                df[col] = pd.to_numeric(df[col], errors='ignore')
            except Exception:
                pass

    # feature engineering
    if 'timestamp' in df.columns and pd.api.types.is_datetime64_any_dtype(df['timestamp']):
        df['hour_of_day'] = df['timestamp'].dt.hour

    # value diff example for a numeric column 'value'
    if 'value' in df.columns and pd.api.types.is_numeric_dtype(df['value']):
        df['value_diff'] = df['value'].diff().fillna(0)

    # normalization
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    if numeric_cols:
        if normalize_method == 'standard':
            scaler = StandardScaler()
        else:
            scaler = MinMaxScaler()
        df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

    return df
