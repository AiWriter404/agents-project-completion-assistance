"""
Stage 5: Statistics
Calculate descriptive and inferential statistics from transformed data
"""

import pandas as pd
import numpy as np
from scipy import stats
import warnings
warnings.filterwarnings('ignore')


def descriptive_statistics(df, numerical_cols):
    """
    Calculate descriptive statistics (mean, median, std, etc.)
    """
    desc_stats = df[numerical_cols].describe().round(4)
    
    # Add additional statistics
    desc_stats.loc['variance'] = df[numerical_cols].var().round(4)
    desc_stats.loc['skewness'] = df[numerical_cols].skew().round(4)
    desc_stats.loc['kurtosis'] = df[numerical_cols].kurtosis().round(4)
    desc_stats.loc['range'] = (df[numerical_cols].max() - df[numerical_cols].min()).round(4)
    
    return desc_stats


def correlation_analysis(df, numerical_cols):
    """
    Calculate correlation matrix between numerical variables
    """
    correlation = df[numerical_cols].corr().round(4)
    return correlation


def hypothesis_testing_ttest(df, col1, col2, group_col):
    """
    Perform Independent T-Test
    H0: Two groups have same mean
    H1: Two groups have different means
    """
    groups = df[group_col].unique()
    group1_data = df[df[group_col] == groups[0]][col1].dropna()
    group2_data = df[df[group_col] == groups[1]][col2].dropna() if len(groups) > 1 else df[df[group_col] == groups[0]][col2].dropna()
    
    t_stat, p_value = stats.ttest_ind(group1_data, group2_data)
    
    return {
        'test': 'Independent T-Test',
        'group1_mean': group1_data.mean().round(4),
        'group2_mean': group2_data.mean().round(4),
        't_statistic': t_stat.round(4),
        'p_value': p_value.round(4),
        'significant_at_0.05': p_value < 0.05
    }


def chi_square_test(df, col1, col2):
    """
    Perform Chi-Square Test for independence
    H0: Two categorical variables are independent
    H1: Two categorical variables are dependent
    """
    contingency_table = pd.crosstab(df[col1], df[col2])
    chi2, p_value, dof, expected = stats.chi2_contingency(contingency_table)
    
    return {
        'test': 'Chi-Square Test',
        'chi_square_statistic': chi2.round(4),
        'p_value': p_value.round(4),
        'degrees_of_freedom': dof,
        'significant_at_0.05': p_value < 0.05,
        'contingency_table': contingency_table
    }


def anova_test(df, numerical_col, group_col):
    """
    Perform ANOVA (Analysis of Variance)
    H0: All group means are equal
    H1: At least one group mean is different
    """
    groups = [group[numerical_col].values for name, group in df.groupby(group_col)]
    f_stat, p_value = stats.f_oneway(*groups)
    
    group_means = df.groupby(group_col)[numerical_col].mean()
    
    return {
        'test': 'ANOVA',
        'f_statistic': f_stat.round(4),
        'p_value': p_value.round(4),
        'significant_at_0.05': p_value < 0.05,
        'group_means': group_means.round(4)
    }


def pearson_correlation_test(df, col1, col2):
    """
    Perform Pearson Correlation Test
    Tests if correlation coefficient is significantly different from 0
    """
    corr, p_value = stats.pearsonr(df[col1], df[col2])
    
    return {
        'test': 'Pearson Correlation',
        'correlation_coefficient': corr.round(4),
        'p_value': p_value.round(4),
        'significant_at_0.05': p_value < 0.05,
        'interpretation': 'Strong' if abs(corr) > 0.7 else 'Moderate' if abs(corr) > 0.5 else 'Weak'
    }


def confidence_interval(df, col, confidence=0.95):
    """
    Calculate confidence interval for mean
    """
    n = len(df[col])
    mean = df[col].mean()
    std_err = df[col].sem()
    
    ci_range = stats.t.ppf((1 + confidence) / 2, n - 1) * std_err
    lower = mean - ci_range
    upper = mean + ci_range
    
    return {
        'mean': mean.round(4),
        'std_error': std_err.round(4),
        f'CI_{int(confidence*100)}%': f"[{lower.round(4)}, {upper.round(4)}]"
    }


def create_summary_statistics(df):
    """
    Create comprehensive summary statistics table
    """
    summary = pd.DataFrame({
        'Count': df.count(),
        'Mean': df.mean().round(4),
        'Median': df.median().round(4),
        'Std Dev': df.std().round(4),
        'Min': df.min().round(4),
        'Max': df.max().round(4),
        'Q1': df.quantile(0.25).round(4),
        'Q3': df.quantile(0.75).round(4),
        'IQR': (df.quantile(0.75) - df.quantile(0.25)).round(4)
    })
    
    return summary


def main():
    # Load sample data
    print("=" * 70)
    print("STAGE 5: STATISTICS")
    print("=" * 70)
    
    try:
        df = pd.read_csv('stage4_transformed_data.csv')
        print("\n✓ Loaded stage4_transformed_data.csv")
    except:
        print("\n⚠ stage4_transformed_data.csv not found. Creating sample data...")
        from stage_04_transform_data import create_sample_data, create_feature_engineering
        df = create_sample_data()
        df = create_feature_engineering(df)
    
    numerical_cols = ['age', 'purchase_amount', 'satisfaction']
    
    # 1. Descriptive Statistics
    print("\n1. DESCRIPTIVE STATISTICS")
    print("-" * 70)
    desc_stats = descriptive_statistics(df, numerical_cols)
    print(desc_stats)
    
    # 2. Correlation Analysis
    print("\n2. CORRELATION ANALYSIS")
    print("-" * 70)
    corr_matrix = correlation_analysis(df, numerical_cols)
    print(corr_matrix)
    
    # 3. Summary Statistics
    print("\n3. SUMMARY STATISTICS TABLE")
    print("-" * 70)
    summary = create_summary_statistics(df[numerical_cols])
    print(summary)
    
    # 4. Pearson Correlation Test
    print("\n4. PEARSON CORRELATION TEST (Purchase Amount vs Satisfaction)")
    print("-" * 70)
    pearson_result = pearson_correlation_test(df, 'purchase_amount', 'satisfaction')
    for key, value in pearson_result.items():
        print(f"   {key}: {value}")
    
    # 5. ANOVA Test
    print("\n5. ANOVA TEST (Age by Category)")
    print("-" * 70)
    anova_result = anova_test(df, 'age', 'category')
    for key, value in anova_result.items():
        print(f"   {key}:\n{value}" if isinstance(value, pd.Series) else f"   {key}: {value}")
    
    # 6. Chi-Square Test
    print("\n6. CHI-SQUARE TEST (Category vs Satisfaction)")
    print("-" * 70)
    chi_result = chi_square_test(df, 'category', 'satisfaction')
    for key, value in chi_result.items():
        if key != 'contingency_table':
            print(f"   {key}: {value}")
    print(f"\n   Contingency Table:\n{chi_result['contingency_table']}")
    
    # 7. Confidence Intervals
    print("\n7. CONFIDENCE INTERVALS (95%)")
    print("-" * 70)
    for col in numerical_cols:
        ci = confidence_interval(df, col)
        print(f"\n   {col}:")
        for key, value in ci.items():
            print(f"      {key}: {value}")
    
    # 8. Distribution Analysis
    print("\n8. DISTRIBUTION ANALYSIS")
    print("-" * 70)
    for col in numerical_cols:
        skewness = df[col].skew()
        kurtosis = df[col].kurtosis()
        print(f"\n   {col}:")
        print(f"      Skewness: {skewness:.4f} {'(Right-skewed)' if skewness > 0 else '(Left-skewed)' if skewness < 0 else '(Symmetric)'}")
        print(f"      Kurtosis: {kurtosis:.4f} {'(Leptokurtic)' if kurtosis > 0 else '(Platykurtic)' if kurtosis < 0 else '(Mesokurtic)'}")
    
    # Save results
    print("\n9. SAVING RESULTS...")
    print("-" * 70)
    desc_stats.to_csv('stage5_descriptive_statistics.csv')
    corr_matrix.to_csv('stage5_correlation_matrix.csv')
    summary.to_csv('stage5_summary_statistics.csv')
    print("   ✓ Saved statistics to CSV files")
    
    return df


if __name__ == "__main__":
    df_stats = main()
