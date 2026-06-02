"""
Stage 6: EDA (Exploratory Data Analysis)
Visualize data patterns and relationships
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 10)


def create_distributions(df, numerical_cols):
    """
    Create histograms and KDE plots for numerical columns
    """
    fig, axes = plt.subplots(len(numerical_cols), 2, figsize=(14, 5*len(numerical_cols)))
    
    for idx, col in enumerate(numerical_cols):
        # Histogram
        axes[idx, 0].hist(df[col], bins=30, color='skyblue', edgecolor='black', alpha=0.7)
        axes[idx, 0].set_title(f'Distribution of {col}', fontsize=12, fontweight='bold')
        axes[idx, 0].set_xlabel(col)
        axes[idx, 0].set_ylabel('Frequency')
        axes[idx, 0].grid(alpha=0.3)
        
        # KDE Plot
        df[col].plot(kind='kde', ax=axes[idx, 1], color='darkblue', linewidth=2)
        axes[idx, 1].set_title(f'Density Plot of {col}', fontsize=12, fontweight='bold')
        axes[idx, 1].set_xlabel(col)
        axes[idx, 1].set_ylabel('Density')
        axes[idx, 1].grid(alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('stage6_distributions.png', dpi=300, bbox_inches='tight')
    print("   [OK] Saved: stage6_distributions.png")
    plt.close()


def create_box_plots(df, numerical_cols, categorical_col):
    """
    Create box plots for numerical variables by category
    """
    fig, axes = plt.subplots(1, len(numerical_cols), figsize=(16, 5))
    
    for idx, col in enumerate(numerical_cols):
        sns.boxplot(data=df, x=categorical_col, y=col, ax=axes[idx], palette='Set2')
        axes[idx].set_title(f'{col} by {categorical_col}', fontsize=12, fontweight='bold')
        axes[idx].set_ylabel(col)
        axes[idx].grid(alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('stage6_box_plots.png', dpi=300, bbox_inches='tight')
    print("   [OK] Saved: stage6_box_plots.png")
    plt.close()


def create_correlation_heatmap(df, numerical_cols):
    """
    Create correlation heatmap
    """
    fig, ax = plt.subplots(figsize=(10, 8))
    
    corr_matrix = df[numerical_cols].corr()
    sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                center=0, square=True, ax=ax, cbar_kws={'label': 'Correlation'})
    
    ax.set_title('Correlation Heatmap', fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('stage6_correlation_heatmap.png', dpi=300, bbox_inches='tight')
    print("   [OK] Saved: stage6_correlation_heatmap.png")
    plt.close()


def create_scatter_plots(df, col1, col2, hue_col=None):
    """
    Create scatter plots with optional coloring by category
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    if hue_col:
        scatter = ax.scatter(df[col1], df[col2], c=pd.factorize(df[hue_col])[0], 
                            cmap='viridis', alpha=0.6, s=100, edgecolors='black', linewidth=0.5)
        plt.colorbar(scatter, ax=ax, label=hue_col)
    else:
        ax.scatter(df[col1], df[col2], alpha=0.6, s=100, color='steelblue', edgecolors='black', linewidth=0.5)
    
    ax.set_xlabel(col1, fontsize=12, fontweight='bold')
    ax.set_ylabel(col2, fontsize=12, fontweight='bold')
    ax.set_title(f'{col1} vs {col2}', fontsize=14, fontweight='bold')
    ax.grid(alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(f'stage6_scatter_{col1}_vs_{col2}.png', dpi=300, bbox_inches='tight')
    print(f"   [OK] Saved: stage6_scatter_{col1}_vs_{col2}.png")
    plt.close()


def create_bar_charts(df, categorical_col, numerical_col, title):
    """
    Create bar charts for categorical analysis
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    
    data_to_plot = df.groupby(categorical_col)[numerical_col].mean().sort_values(ascending=False)
    colors = plt.cm.Set3(np.linspace(0, 1, len(data_to_plot)))
    
    bars = ax.bar(data_to_plot.index, data_to_plot.values, color=colors, edgecolor='black', linewidth=1.5)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.2f}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    ax.set_xlabel(categorical_col, fontsize=12, fontweight='bold')
    ax.set_ylabel(f'Average {numerical_col}', fontsize=12, fontweight='bold')
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.grid(alpha=0.3, axis='y')
    
    plt.tight_layout()
    filename = f'stage6_{title.lower().replace(" ", "_")}.png'
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"   [OK] Saved: {filename}")
    plt.close()


def create_pair_plot(df, numerical_cols):
    """
    Create pair plot showing relationships between all numerical variables
    """
    # Select only numerical columns
    df_numerical = df[numerical_cols]
    
    g = sns.pairplot(df_numerical, diag_kind='hist', plot_kws={'alpha': 0.6, 'edgecolor': 'black'})
    g.fig.suptitle('Pair Plot - All Numerical Variables', fontsize=14, fontweight='bold', y=1.001)
    
    plt.savefig('stage6_pair_plot.png', dpi=300, bbox_inches='tight')
    print("   [OK] Saved: stage6_pair_plot.png")
    plt.close()


def create_category_count_plot(df, categorical_col):
    """
    Create count plots for categorical variables
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    counts = df[categorical_col].value_counts().sort_values(ascending=False)
    colors = plt.cm.Set2(np.linspace(0, 1, len(counts)))
    
    bars = ax.bar(counts.index, counts.values, color=colors, edgecolor='black', linewidth=1.5)
    
    # Add count labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    ax.set_xlabel(categorical_col, fontsize=12, fontweight='bold')
    ax.set_ylabel('Count', fontsize=12, fontweight='bold')
    ax.set_title(f'Distribution of {categorical_col}', fontsize=14, fontweight='bold')
    ax.grid(alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig(f'stage6_count_plot_{categorical_col}.png', dpi=300, bbox_inches='tight')
    print(f"   [OK] Saved: stage6_count_plot_{categorical_col}.png")
    plt.close()


def create_violin_plots(df, numerical_cols, categorical_col):
    """
    Create violin plots for distributions by category
    """
    fig, axes = plt.subplots(1, len(numerical_cols), figsize=(16, 5))
    
    for idx, col in enumerate(numerical_cols):
        sns.violinplot(data=df, x=categorical_col, y=col, ax=axes[idx], palette='muted')
        axes[idx].set_title(f'{col} by {categorical_col}', fontsize=12, fontweight='bold')
        axes[idx].set_ylabel(col)
        axes[idx].grid(alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('stage6_violin_plots.png', dpi=300, bbox_inches='tight')
    print("   ✓ Saved: stage6_violin_plots.png")
    plt.close()


def create_missing_data_visualization(df):
    """
    Visualize missing data
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    
    missing_data = df.isnull().sum().sort_values(ascending=False)
    missing_percent = (missing_data / len(df) * 100).round(2)
    
    colors = ['red' if x > 0 else 'green' for x in missing_data.values]
    bars = ax.barh(missing_data.index, missing_percent.values, color=colors, edgecolor='black', linewidth=1.5)
    
    # Add percentage labels
    for idx, (bar, val) in enumerate(zip(bars, missing_percent.values)):
        ax.text(val, bar.get_y() + bar.get_height()/2., f'{val:.1f}%',
                ha='left', va='center', fontsize=10, fontweight='bold')
    
    ax.set_xlabel('Missing Data Percentage (%)', fontsize=12, fontweight='bold')
    ax.set_title('Missing Data Analysis', fontsize=14, fontweight='bold')
    ax.set_xlim(0, max(missing_percent.values) + 5)
    
    plt.tight_layout()
    plt.savefig('stage6_missing_data.png', dpi=300, bbox_inches='tight')
    print("   [OK] Saved: stage6_missing_data.png")
    plt.close()


def generate_eda_summary(df):
    """
    Generate text summary of EDA findings
    """
    summary = []
    summary.append("=" * 70)
    summary.append("EDA SUMMARY REPORT")
    summary.append("=" * 70)
    
    summary.append(f"\nDataset Shape: {df.shape}")
    summary.append(f"Total Records: {df.shape[0]}")
    summary.append(f"Total Features: {df.shape[1]}")
    
    summary.append(f"\nData Types:")
    for dtype in df.dtypes.unique():
        cols = df.select_dtypes(include=[dtype]).columns.tolist()
        summary.append(f"  {dtype}: {cols}")
    
    summary.append(f"\nMissing Data:")
    missing = df.isnull().sum()
    if missing.sum() == 0:
        summary.append("  No missing values found!")
    else:
        for col, count in missing[missing > 0].items():
            summary.append(f"  {col}: {count} ({count/len(df)*100:.2f}%)")
    
    summary.append(f"\nNumerical Features Statistics:")
    for col in df.select_dtypes(include=[np.number]).columns:
        summary.append(f"  {col}: mean={df[col].mean():.2f}, std={df[col].std():.2f}, range=[{df[col].min():.2f}, {df[col].max():.2f}]")
    
    summary.append(f"\nCategorical Features:")
    for col in df.select_dtypes(include=['object']).columns:
        unique_count = df[col].nunique()
        summary.append(f"  {col}: {unique_count} unique values")
    
    return "\n".join(summary)


def main():
    print("=" * 70)
    print("STAGE 6: EXPLORATORY DATA ANALYSIS (EDA)")
    print("=" * 70)
    
    # Load data
    try:
        df = pd.read_csv('stage4_transformed_data.csv')
        print("\n[OK] Loaded stage4_transformed_data.csv")
    except:
        print("\n[WARN] stage4_transformed_data.csv not found. Creating sample data...")
        from stage_04_transform_data import create_sample_data, create_feature_engineering
        df = create_sample_data()
        df = create_feature_engineering(df)
    
    numerical_cols = ['age', 'purchase_amount', 'satisfaction']
    categorical_col = 'category'
    
    print("\n1. CHECKING DATA QUALITY")
    print("-" * 70)
    print(f"   Shape: {df.shape}")
    print(f"   Missing values: {df.isnull().sum().sum()}")
    print(f"   Duplicates: {df.duplicated().sum()}")
    
    print("\n2. CREATING VISUALIZATIONS")
    print("-" * 70)
    
    # Distribution plots
    print("\n   Creating distribution plots...")
    create_distributions(df, numerical_cols)
    
    # Correlation heatmap
    print("   Creating correlation heatmap...")
    create_correlation_heatmap(df, numerical_cols)
    
    # Box plots
    print("   Creating box plots...")
    create_box_plots(df, numerical_cols, categorical_col)
    
    # Scatter plots
    print("   Creating scatter plots...")
    create_scatter_plots(df, 'age', 'purchase_amount', hue_col='category')
    create_scatter_plots(df, 'purchase_amount', 'satisfaction')
    
    # Bar charts
    print("   Creating bar charts...")
    create_bar_charts(df, categorical_col, 'purchase_amount', f'Average Purchase Amount by {categorical_col}')
    create_bar_charts(df, categorical_col, 'satisfaction', f'Average Satisfaction by {categorical_col}')
    
    # Pair plot
    print("   Creating pair plot...")
    create_pair_plot(df, numerical_cols)
    
    # Violin plots
    print("   Creating violin plots...")
    create_violin_plots(df, numerical_cols, categorical_col)
    
    # Category count plot
    print("   Creating count plot...")
    create_category_count_plot(df, categorical_col)
    
    # Missing data visualization
    print("   Creating missing data visualization...")
    create_missing_data_visualization(df)
    
    # Generate summary report
    print("\n3. EDA SUMMARY REPORT")
    print("-" * 70)
    summary_report = generate_eda_summary(df)
    print(summary_report)
    
    # Save summary to file
    with open('stage6_eda_summary_report.txt', 'w') as f:
        f.write(summary_report)
    print("\n   [OK] Saved: stage6_eda_summary_report.txt")
    
    print("\n" + "=" * 70)
    print("[OK] EDA COMPLETE - All visualizations saved!")
    print("=" * 70)
    
    return df


if __name__ == "__main__":
    df_eda = main()
