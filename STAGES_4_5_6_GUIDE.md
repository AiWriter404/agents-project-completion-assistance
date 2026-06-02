# Complete Guide to Stages 4, 5, and 6

## Overview
This guide covers the three critical stages of data analysis:
- **Stage 4**: Transform Data - Prepare data for analysis
- **Stage 5**: Statistics - Calculate key metrics
- **Stage 6**: EDA - Visualize and explore data

---

## Stage 4: Transform Data

### What is Data Transformation?
Data transformation converts raw or cleaned data into a format suitable for analysis and modeling.

### Key Techniques

#### 1. **Feature Engineering**
Creating new derived features from existing data.

```python
# Create age groups
df['age_group'] = pd.cut(df['age'], 
                         bins=[0, 25, 40, 60, 100],
                         labels=['18-25', '26-40', '41-60', '60+'])

# Extract date features
df['purchase_year'] = df['purchase_date'].dt.year
df['purchase_month'] = df['purchase_date'].dt.month
df['purchase_day_of_week'] = df['purchase_date'].dt.day_name()
```

#### 2. **Encoding Categorical Variables**
Converting categories into numerical format (One-Hot Encoding).

```python
# One-Hot Encoding
df_encoded = pd.get_dummies(df, columns=['category'], drop_first=True)
# Creates binary columns: category_Electronics, category_Food, etc.
```

#### 3. **Normalization (Min-Max Scaling)**
Scale numerical data to 0-1 range.

Formula: (x - min) / (max - min)

```python
min_val = df['purchase_amount'].min()
max_val = df['purchase_amount'].max()
df['purchase_amount_normalized'] = (df['purchase_amount'] - min_val) / (max_val - min_val)
```

#### 4. **Standardization (Z-Score)**
Scale data to have mean=0 and std=1.

Formula: (x - mean) / std_dev

```python
mean_val = df['age'].mean()
std_val = df['age'].std()
df['age_standardized'] = (df['age'] - mean_val) / std_val
```

#### 5. **Aggregation**
Summarize data by groups.

```python
# Group by category and calculate statistics
df.groupby('category').agg({
    'purchase_amount': ['sum', 'mean', 'count'],
    'satisfaction': 'mean'
})
```

#### 6. **Pivot Tables**
Cross-tabulate data for analysis.

```python
# Create pivot table: Age Group vs Category
pivot = pd.pivot_table(df, 
                       values='purchase_amount', 
                       index='age_group', 
                       columns='category',
                       aggfunc='mean')
```

### Running Stage 4
```bash
python 04_transform_data.py
```

Output:
- `stage4_transformed_data.csv` - Transformed dataset

---

## Stage 5: Statistics

### What is Statistics?
Statistics involves calculating descriptive measures and testing hypotheses about data.

### Key Concepts

#### 1. **Descriptive Statistics**
Summarize data with numbers like mean, median, standard deviation.

```python
df[['age', 'purchase_amount', 'satisfaction']].describe()
```

| Statistic | Meaning |
|-----------|---------|
| **Mean** | Average value |
| **Median** | Middle value (50th percentile) |
| **Std Dev** | Spread of data around mean |
| **Min/Max** | Lowest/highest values |
| **Skewness** | Asymmetry of distribution (-1 to 1) |
| **Kurtosis** | Tail heaviness of distribution |

#### 2. **Correlation Analysis**
Measure relationship between variables (-1 to 1).

```python
correlation_matrix = df[numerical_cols].corr()
# -1: Perfect negative correlation
#  0: No correlation
#  1: Perfect positive correlation
```

#### 3. **Hypothesis Tests**

**Pearson Correlation Test**
- Test if correlation between two variables is statistically significant
- H₀: No correlation (r = 0)
- H₁: Correlation exists (r ≠ 0)

```python
from scipy import stats
corr, p_value = stats.pearsonr(df['age'], df['purchase_amount'])
# p_value < 0.05 → reject H₀ (significant correlation)
```

**ANOVA (Analysis of Variance)**
- Test if means of multiple groups are equal
- H₀: All group means are equal
- H₁: At least one group mean is different

```python
# Test if age differs by category
f_stat, p_value = stats.f_oneway(
    df[df['category']=='Electronics']['age'],
    df[df['category']=='Clothing']['age'],
    df[df['category']=='Food']['age'],
    df[df['category']=='Books']['age']
)
# p_value < 0.05 → reject H₀ (means are significantly different)
```

**Chi-Square Test**
- Test independence between categorical variables
- H₀: Variables are independent
- H₁: Variables are dependent

```python
from scipy.stats import chi2_contingency
contingency = pd.crosstab(df['category'], df['satisfaction'])
chi2, p_value, dof, expected = chi2_contingency(contingency)
# p_value < 0.05 → reject H₀ (variables are dependent)
```

#### 4. **Confidence Intervals**
Range where true population parameter likely lies.

```python
# 95% CI for mean age
from scipy import stats
n = len(df['age'])
mean = df['age'].mean()
std_err = df['age'].sem()
ci_range = stats.t.ppf(0.975, n-1) * std_err
lower = mean - ci_range
upper = mean + ci_range
# We're 95% confident true mean is between lower and upper
```

#### 5. **Interpretation Guide**

| Test | P-value < 0.05 | Interpretation |
|------|---|---|
| Correlation | Yes | Significant relationship exists |
| ANOVA | Yes | Group means differ significantly |
| Chi-Square | Yes | Variables are dependent |

### Running Stage 5
```bash
python 05_statistics.py
```

Output:
- `stage5_descriptive_statistics.csv` - Summary statistics
- `stage5_correlation_matrix.csv` - Correlation coefficients
- `stage5_summary_statistics.csv` - Detailed statistics table
- Console output with hypothesis test results

---

## Stage 6: EDA (Exploratory Data Analysis)

### What is EDA?
EDA uses visualizations and statistics to discover patterns, relationships, and anomalies in data.

### Key Visualizations

#### 1. **Histogram**
Shows frequency distribution of numerical data.

```python
plt.hist(df['age'], bins=30, color='skyblue', edgecolor='black')
plt.title('Distribution of Age')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()
```

**Use case**: Identify shape of distribution (normal, skewed, multimodal)

#### 2. **KDE Plot (Density Plot)**
Smooth representation of distribution.

```python
df['age'].plot(kind='kde', color='darkblue', linewidth=2)
plt.title('Density Plot of Age')
plt.show()
```

**Use case**: Compare shapes of multiple distributions

#### 3. **Box Plot**
Shows quartiles, median, and outliers.

```python
sns.boxplot(data=df, x='category', y='purchase_amount', palette='Set2')
plt.title('Purchase Amount by Category')
plt.show()
```

**Use case**: Compare distributions across categories

#### 4. **Scatter Plot**
Shows relationship between two numerical variables.

```python
plt.scatter(df['age'], df['purchase_amount'], alpha=0.6, s=100)
plt.xlabel('Age')
plt.ylabel('Purchase Amount')
plt.title('Age vs Purchase Amount')
plt.show()
```

**Use case**: Detect correlation and outliers

#### 5. **Correlation Heatmap**
Visualizes correlation matrix.

```python
corr_matrix = df[['age', 'purchase_amount', 'satisfaction']].corr()
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0)
plt.title('Correlation Heatmap')
plt.show()
```

**Use case**: Identify which variables are correlated

#### 6. **Bar Chart**
Shows categorical data as bars.

```python
df.groupby('category')['purchase_amount'].mean().sort_values(ascending=False).plot(kind='bar')
plt.title('Average Purchase Amount by Category')
plt.xlabel('Category')
plt.ylabel('Average Purchase Amount')
plt.show()
```

**Use case**: Compare values across categories

#### 7. **Violin Plot**
Combines box plot with density plot.

```python
sns.violinplot(data=df, x='category', y='purchase_amount', palette='muted')
plt.title('Purchase Amount Distribution by Category')
plt.show()
```

**Use case**: See full distribution shape across categories

#### 8. **Pair Plot**
Shows relationships between all numerical variables.

```python
sns.pairplot(df[['age', 'purchase_amount', 'satisfaction']], diag_kind='hist')
plt.show()
```

**Use case**: Quick overview of all variable relationships

#### 9. **Heatmap of Missing Data**
Shows missing values per column.

```python
missing_data = df.isnull().sum() / len(df) * 100
sns.heatmap(missing_data.reshape(-1,1), annot=True, fmt='.1f', cmap='Reds')
plt.show()
```

**Use case**: Identify missing data patterns

### EDA Checklist
- [ ] Check dataset shape and data types
- [ ] Identify missing values and outliers
- [ ] Analyze distributions of numerical variables
- [ ] Check relationships between variables (correlation)
- [ ] Compare groups (by categories)
- [ ] Identify patterns and anomalies
- [ ] Generate insights and hypotheses

### Running Stage 6
```bash
python 06_eda.py
```

Output:
- `stage6_distributions.png` - Histograms and KDE plots
- `stage6_correlation_heatmap.png` - Correlation visualization
- `stage6_box_plots.png` - Box plots by category
- `stage6_scatter_*.png` - Scatter plots
- `stage6_pair_plot.png` - Pair plot
- `stage6_violin_plots.png` - Violin plots
- `stage6_count_plot_*.png` - Category counts
- `stage6_missing_data.png` - Missing data analysis
- `stage6_eda_summary_report.txt` - Text summary

---

## Quick Start

### 1. Run All Three Stages
```bash
# Stage 4: Transform Data
python 04_transform_data.py

# Stage 5: Statistics
python 05_statistics.py

# Stage 6: EDA
python 06_eda.py
```

### 2. Use in Jupyter Notebook
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Import the functions
from stage_04_transform_data import create_feature_engineering
from stage_05_statistics import descriptive_statistics, correlation_analysis
from stage_06_eda import create_distributions, create_correlation_heatmap

# Load data
df = pd.read_csv('your_data.csv')

# Transform
df = create_feature_engineering(df)

# Statistics
stats = descriptive_statistics(df, ['age', 'purchase_amount'])

# Visualize
create_distributions(df, ['age', 'purchase_amount', 'satisfaction'])
```

---

## Best Practices

### Transform Data
✓ Handle missing values before transformation
✓ Document all derived features
✓ Keep original features for reference
✓ Use appropriate scaling based on algorithm needs

### Statistics
✓ Always check assumptions (normality, equal variance)
✓ Use significance level (α = 0.05) for hypothesis tests
✓ Report both test statistic and p-value
✓ Interpret results in business context

### EDA
✓ Create visualizations before statistical testing
✓ Look for outliers and anomalies
✓ Check assumptions visually
✓ Create subsets to explore relationships
✓ Generate hypotheses for validation

---

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Column not found | Check column names: `df.columns` |
| File not found | Ensure CSV exists in same directory |
| Empty plots | Check if data exists: `df.head()` |
| Memory error | Use `df.sample(10000)` for large files |
| Visualization issues | Ensure matplotlib/seaborn installed: `pip install matplotlib seaborn` |

---

## Next Steps
After completing these 3 stages:
1. **Stage 7**: Visualization - Create polished charts
2. **Stage 8**: Insights - Generate findings
3. **Stage 9**: Recommendations - Provide actionable insights
4. **Stage 10**: Report - Document results
5. **Stage 11**: Dashboard - Create interactive dashboard

---

Happy Analyzing! 📊
