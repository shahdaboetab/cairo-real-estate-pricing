import pandas as pd
import numpy as np

def create_price_per_sqm(df):
    """Calculate price per square meter."""
    df['price_per_sqm'] = df['price_egp'] / df['area_sqm']
    return df

def create_amenity_count(df, amenity_cols):
    """Count the number of amenities present."""
    df['amenity_count'] = df[amenity_cols].sum(axis=1)
    return df

def create_proximity_score(df, distance_cols):
    """Calculate proximity score based on distances to key locations."""
    def proximity_score(row):
        score = 0.0
        for col in distance_cols:
            value = row[col]
            if pd.notna(value) and value > 0:
                score += 1.0 / value
        return score
    
    df['proximity_score'] = df.apply(proximity_score, axis=1)
    return df

def build_features(df):
    """Build all features for the dataset."""
    amenity_cols = ['has_balcony', 'has_parking', 'has_security', 'has_amenities', 'is_negotiable']
    distance_cols = ['distance_to_auc_km', 'distance_to_mall_km', 'distance_to_metro_km']
    
    df = create_price_per_sqm(df)
    df = create_amenity_count(df, amenity_cols)
    df = create_proximity_score(df, distance_cols)
    
    return df