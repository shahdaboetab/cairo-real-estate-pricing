import pytest
import pandas as pd
from src.cairo_pricing.data.load_data import load_data
from src.cairo_pricing.data.preprocess import preprocess_data

def test_load_data():
    df = load_data('data/raw/cairo_real_estate_dataset.csv')
    assert isinstance(df, pd.DataFrame)
    assert not df.empty
    assert 'price_egp' in df.columns
    assert 'area_sqm' in df.columns

def test_preprocess_data():
    df = load_data('data/raw/cairo_real_estate_dataset.csv')
    processed_df = preprocess_data(df)
    assert 'price_egp' in processed_df.columns
    assert 'area_sqm' in processed_df.columns
    assert processed_df['price_egp'].isnull().sum() == 0
    assert processed_df['area_sqm'].isnull().sum() == 0
    assert processed_df.shape[0] < df.shape[0]  # Check if rows were dropped due to missing values