"""
Stage 4: Transform Data
Converts cleaned data into formats suitable for analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def create_sample_data():
    """Create sample cleaned data for transformation"""
    np.random.seed(42)
    
    data = {
        'customer_id': range(1, 101),
        'age': np.random.randint(18, 80, 100),
        'purchase_amount': np.random.uniform(50, 5000, 100),
        'purchase_date': [datetime(2024, 1, 1) + timedelta(days=int(x)) for x in np.random.randint(0, 365, 100)],
        'category': np.random.choice(['Electronics', 'Clothing', 'Food', 'Books'], 100),
        'satisfaction': np.random.choice([1, 2, 3, 4, 5], 100)
    }
    
    df = pd.DataFrame(data)
    return df


def encode_categorical_variables(df, categorical_cols):
    """
    Convert categorical variables to numerical format
    Using One-Hot Encoding
    """
    df_encoded = pd.get_dummies(df, columns=categorical_cols, drop_first=True)
    return df_encoded


def normalize_numerical_data(df, numerical_cols):
    """
    Normalize numerical data to 0-1 range (Min-Max Scaling)
    Formula: (x - min) / (max - min)
    """
    df_normalized = df.copy()
    
    for col in numerical_cols:
        min_val = df_normalized[col].min()
        max_val = df_normalized[col].max()
        df_normalized[col] = (df_normalized[col] - min_val) / (max_val - min_val)
    
    return df_normalized


def standardize_numerical_data(df, numerical_cols):
    """
    Standardize numerical data (Z-score normalization)
    Formula: (x - mean) / std_dev
    """
    df_standardized = df.copy()
    
    for col in numerical_cols:
        mean_val = df_standardized[col].mean()
        std_val = df_standardized[col].std()
        df_standardized[col] = (df_standardized[col] - mean_val) / std_val
    
    return df_standardized


def create_feature_engineering(df):
    """
    Create new derived features from existing data
    """
    df_features = df.copy()
    
    # Create age groups
    df_features['age_group'] = pd.cut(df_features['age'], 
                                      bins=[0, 25, 40, 60, 100],
                                      labels=['18-25', '26-40', '41-60', '60+'])
    
    # Create purchase amount brackets
    df_features['spending_level'] = pd.cut(df_features['purchase_amount'],
                                           bins=[0, 500, 2000, 5000],
                                           labels=['Low', 'Medium', 'High'])
    
    # Extract date features
    df_features['purchase_year'] = df_features['purchase_date'].dt.year
    df_features['purchase_month'] = df_features['purchase_date'].dt.month
    df_features['purchase_day_of_week'] = df_features['purchase_date'].dt.day_name()
    
    # Create satisfaction category
    df_features['satisfaction_level'] = pd.cut(df_features['satisfaction'],
                                               bins=[0, 2, 3, 5],
                                               labels=['Low', 'Medium', 'High'])
    
    return df_features


def aggregate_by_category(df):
    """
    Aggregate data by category for summary statistics
    """
    aggregation = df.groupby('category').agg({
        'purchase_amount': ['sum', 'mean', 'count'],
        'satisfaction': 'mean'
    }).round(2)
    
    aggregation.columns = ['total_sales', 'avg_purchase', 'num_purchases', 'avg_satisfaction']
    
    return aggregation


def create_pivot_tables(df):
    """
    Create pivot tables for cross-tabulation analysis
    """
    # Pivot: Age Group vs Category
    pivot1 = pd.pivot_table(df, 
                            values='purchase_amount', 
                            index='age_group', 
                            columns='category',
                            aggfunc='mean')
    
    # Pivot: Spending Level vs Satisfaction
    pivot2 = pd.pivot_table(df,
                            values='satisfaction',
                            index='spending_level',
                            columns='satisfaction_level',
                            aggfunc='count',
                            fill_value=0)
    
    return pivot1, pivot2


def main():
    print("=" * 60)
    print("STAGE 4: TRANSFORM DATA")
    print("=" * 60)
    
    # Load/Create sample data
    print("\n1. Loading sample cleaned data...")
    df = create_sample_data()
    print(f"   Shape: {df.shape}")
    print(f"\n   First few rows:\n{df.head()}")
    
    # Feature Engineering
    print("\n2. Creating new features...")
    df_features = create_feature_engineering(df)
    print(f"\n   New columns added: age_group, spending_level, purchase dates")
    print(f"\n   Data with features:\n{df_features.head()}")
    
    # Encode categorical variables
    print("\n3. Encoding categorical variables...")
    df_encoded = encode_categorical_variables(df_features, ['category', 'age_group', 'spending_level', 'satisfaction_level', 'purchase_day_of_week'])
    print(f"   Shape after encoding: {df_encoded.shape}")
    print(f"   Columns: {df_encoded.columns.tolist()[:10]}")
    
    # Normalize numerical columns
    print("\n4. Normalizing numerical data (0-1 range)...")
    numerical_cols = ['age', 'purchase_amount', 'satisfaction', 'purchase_year', 'purchase_month']
    df_normalized = normalize_numerical_data(df_features, numerical_cols)
    print(f"   Normalized ranges:")
    for col in numerical_cols:
        print(f"   {col}: [{df_normalized[col].min():.2f}, {df_normalized[col].max():.2f}]")
    
    # Standardize data
    print("\n5. Standardizing numerical data (Z-score)...")
    df_standardized = standardize_numerical_data(df_features, numerical_cols)
    print(f"   Standardized statistics:")
    for col in numerical_cols:
        print(f"   {col}: mean={df_standardized[col].mean():.4f}, std={df_standardized[col].std():.4f}")
    
    # Aggregation
    print("\n6. Aggregating data by category...")
    agg_data = aggregate_by_category(df_features)
    print(f"\n{agg_data}")
    
    # Pivot Tables
    print("\n7. Creating pivot tables...")
    pivot1, pivot2 = create_pivot_tables(df_features)
    print(f"\n   Pivot 1: Average Purchase Amount by Age Group and Category")
    print(pivot1)
    print(f"\n   Pivot 2: Satisfaction Count by Spending Level")
    print(pivot2)
    
    # Save transformed data
    print("\n8. Saving transformed data...")
    df_features.to_csv('stage4_transformed_data.csv', index=False)
    print("   ✓ Saved to 'stage4_transformed_data.csv'")
    
    return df_features


if __name__ == "__main__":
    df_transformed = main()
