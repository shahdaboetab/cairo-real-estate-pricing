# Cairo Real Estate Pricing Project - Utility Functions

def load_data(file_path):
    """Load data from a CSV file."""
    import pandas as pd
    return pd.read_csv(file_path)

def save_data(df, file_path):
    """Save DataFrame to a CSV file."""
    df.to_csv(file_path, index=False)

def clean_column_names(df):
    """Clean column names by stripping whitespace and converting to lowercase."""
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    return df

def handle_missing_values(df, strategy='drop'):
    """Handle missing values in the DataFrame."""
    if strategy == 'drop':
        return df.dropna()
    elif strategy == 'mean':
        return df.fillna(df.mean())
    elif strategy == 'median':
        return df.fillna(df.median())
    elif strategy == 'mode':
        return df.fillna(df.mode().iloc[0])
    else:
        raise ValueError("Invalid strategy. Choose from 'drop', 'mean', 'median', or 'mode'.")