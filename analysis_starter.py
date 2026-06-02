"""
JUPYTER NOTEBOOK STARTER CODE
Save as: analysis_notebook.py or use with Jupyter

This file contains starter code for interactive data analysis
using stages 4, 5, and 6 scripts.
"""

# ============================================================================
# CELL 1: IMPORTS
# ============================================================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("Libraries imported successfully!")

# ============================================================================
# CELL 2: LOAD DATA
# ============================================================================
# Load the transformed data from Stage 4
df = pd.read_csv('stage4_transformed_data.csv')

print(f"Data loaded successfully!")
print(f"Shape: {df.shape}")
print(f"\nFirst 5 rows:")
print(df.head())

# ============================================================================
# CELL 3: QUICK OVERVIEW
# ============================================================================
print("\n" + "="*60)
print("DATA OVERVIEW")
print("="*60)

print(f"\nData Types:")
print(df.dtypes)

print(f"\nMissing Values:")
print(df.isnull().sum())

print(f"\nBasic Statistics:")
print(df.describe())

# ============================================================================
# CELL 4: DISTRIBUTIONS
# ============================================================================
# Explore distributions of key variables
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# Age distribution
axes[0].hist(df['age'], bins=20, color='skyblue', edgecolor='black')
axes[0].set_title('Age Distribution')
axes[0].set_xlabel('Age')
axes[0].set_ylabel('Count')

# Purchase Amount distribution
axes[1].hist(df['purchase_amount'], bins=20, color='lightcoral', edgecolor='black')
axes[1].set_title('Purchase Amount Distribution')
axes[1].set_xlabel('Purchase Amount ($)')
axes[1].set_ylabel('Count')

# Satisfaction distribution
axes[2].hist(df['satisfaction'], bins=5, color='lightgreen', edgecolor='black')
axes[2].set_title('Satisfaction Distribution')
axes[2].set_xlabel('Satisfaction (1-5)')
axes[2].set_ylabel('Count')

plt.tight_layout()
plt.savefig('quick_distributions.png', dpi=150)
plt.show()

# ============================================================================
# CELL 5: CORRELATION ANALYSIS
# ============================================================================
# Check correlations between numerical variables
numerical_cols = ['age', 'purchase_amount', 'satisfaction']
corr_matrix = df[numerical_cols].corr()

print("\nCorrelation Matrix:")
print(corr_matrix.round(4))

# Visualize
plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0, square=True)
plt.title('Correlation Heatmap')
plt.savefig('quick_correlation.png', dpi=150)
plt.show()

# ============================================================================
# CELL 6: CATEGORY ANALYSIS
# ============================================================================
# Compare purchase amount across categories
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Box plot
sns.boxplot(data=df, x='category', y='purchase_amount', ax=axes[0], palette='Set2')
axes[0].set_title('Purchase Amount by Category')
axes[0].set_ylabel('Purchase Amount ($)')

# Bar plot of average
category_avg = df.groupby('category')['purchase_amount'].mean().sort_values(ascending=False)
axes[1].bar(category_avg.index, category_avg.values, color='skyblue', edgecolor='black')
axes[1].set_title('Average Purchase Amount by Category')
axes[1].set_ylabel('Average Amount ($)')

for i, v in enumerate(category_avg.values):
    axes[1].text(i, v + 50, f'${v:.0f}', ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig('quick_category_analysis.png', dpi=150)
plt.show()

# ============================================================================
# CELL 7: STATISTICAL TESTS
# ============================================================================
print("\n" + "="*60)
print("STATISTICAL TESTS")
print("="*60)

# Pearson Correlation Test
corr_coef, p_value = stats.pearsonr(df['age'], df['purchase_amount'])
print(f"\nPearson Correlation (Age vs Purchase Amount):")
print(f"  Correlation: {corr_coef:.4f}")
print(f"  P-value: {p_value:.4f}")
print(f"  Significant: {'Yes (p < 0.05)' if p_value < 0.05 else 'No (p >= 0.05)'}")

# ANOVA Test
groups = [group['age'].values for name, group in df.groupby('category')]
f_stat, p_anova = stats.f_oneway(*groups)
print(f"\nANOVA Test (Age by Category):")
print(f"  F-statistic: {f_stat:.4f}")
print(f"  P-value: {p_anova:.4f}")
print(f"  Significant: {'Yes (p < 0.05)' if p_anova < 0.05 else 'No (p >= 0.05)'}")

# Mean by category
print(f"\nMean Age by Category:")
print(df.groupby('category')['age'].mean().round(2))

# ============================================================================
# CELL 8: CUSTOM ANALYSIS
# ============================================================================
# Example 1: Analyze high spenders
print("\n" + "="*60)
print("CUSTOM ANALYSIS: HIGH SPENDERS")
print("="*60)

high_spenders = df[df['purchase_amount'] > df['purchase_amount'].quantile(0.75)]
print(f"\nHigh Spenders (top 25% by purchase amount): {len(high_spenders)} customers")
print(f"Average Age: {high_spenders['age'].mean():.1f}")
print(f"Average Satisfaction: {high_spenders['satisfaction'].mean():.2f}")
print(f"\nCategory Breakdown:")
print(high_spenders['category'].value_counts())

# ============================================================================
# CELL 9: AGE GROUP ANALYSIS
# ============================================================================
# Analyze by age groups
print("\n" + "="*60)
print("ANALYSIS BY AGE GROUP")
print("="*60)

age_analysis = df.groupby('age_group').agg({
    'customer_id': 'count',
    'purchase_amount': ['mean', 'sum'],
    'satisfaction': 'mean'
}).round(2)

age_analysis.columns = ['count', 'avg_purchase', 'total_sales', 'avg_satisfaction']
print(age_analysis)

# ============================================================================
# CELL 10: KEY INSIGHTS
# ============================================================================
print("\n" + "="*60)
print("KEY INSIGHTS FROM ANALYSIS")
print("="*60)

print(f"""
1. DATASET OVERVIEW:
   - Total customers: {len(df)}
   - Age range: {df['age'].min():.0f} - {df['age'].max():.0f} years
   - Avg age: {df['age'].mean():.1f} years
   - Total sales: ${df['purchase_amount'].sum():,.2f}
   - Avg purchase: ${df['purchase_amount'].mean():,.2f}

2. CORRELATIONS:
   - Age vs Purchase Amount: {corr_coef:.4f} (weak)
   - Most correlated variables need further investigation

3. CATEGORY PERFORMANCE:
   - Best category: {category_avg.idxmax()} (${category_avg.max():,.2f})
   - Worst category: {category_avg.idxmin()} (${category_avg.min():,.2f})

4. SATISFACTION:
   - Average rating: {df['satisfaction'].mean():.2f} / 5.0
   - Satisfaction range: {df['satisfaction'].min():.0f} - {df['satisfaction'].max():.0f}

5. AGE GROUP INSIGHTS:
   - Largest group: {df['age_group'].value_counts().idxmax()} ({df['age_group'].value_counts().max()} customers)
   - Highest spending group: {age_analysis['avg_purchase'].idxmax()}
""")

# ============================================================================
# CELL 11: EXPORT SUMMARY
# ============================================================================
# Create and save a summary report
summary_report = f"""
DATA ANALYSIS SUMMARY REPORT
Generated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

DATASET:
- Records: {len(df)}
- Features: {len(df.columns)}
- Missing values: {df.isnull().sum().sum()}

NUMERICAL SUMMARY:
{df[['age', 'purchase_amount', 'satisfaction']].describe().to_string()}

KEY CORRELATIONS:
{corr_matrix.to_string()}

CATEGORY PERFORMANCE:
{df.groupby('category')[['purchase_amount', 'satisfaction']].agg(['mean', 'count']).to_string()}

TOP 5 CUSTOMERS BY PURCHASE:
{df.nlargest(5, 'purchase_amount')[['customer_id', 'age', 'purchase_amount', 'category', 'satisfaction']].to_string()}
"""

with open('analysis_summary.txt', 'w') as f:
    f.write(summary_report)

print("\n✓ Summary saved to 'analysis_summary.txt'")

# ============================================================================
# CELL 12: NEXT STEPS
# ============================================================================
print("\n" + "="*60)
print("NEXT STEPS")
print("="*60)

print("""
1. EXPLORE DEEPER:
   - Add more filters and conditions
   - Investigate outliers
   - Look for patterns by time period

2. PREDICTIVE MODELING:
   - Predict purchase amount from age
   - Predict satisfaction from purchase behavior
   - Identify customer segments

3. VISUALIZATION:
   - Create polished charts for presentations
   - Build interactive dashboards
   - Export results for stakeholders

4. ACTION ITEMS:
   - Formulate recommendations
   - Plan business initiatives
   - Set up monitoring

For more information, see STAGES_4_5_6_GUIDE.md
""")

print("\n[ANALYSIS COMPLETE]")
