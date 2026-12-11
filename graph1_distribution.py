"""
Graph 1 - Distribution of Supply Chain Emission Factors
Outputs:
  output/1_distribution_histogram.png
  output/1_boxplot_log_scale.png
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("output", exist_ok=True)

df = pd.read_csv("SupplyChain.csv").drop_duplicates()

num_cols = [
    'Supply Chain Emission Factors without Margins',
    'Margins of Supply Chain Emission Factors',
    'Supply Chain Emission Factors with Margins'
]

# 1. Histogram with KDE
plt.figure(figsize=(8, 5))
sns.histplot(df['Supply Chain Emission Factors with Margins'], bins=40, kde=True, color='teal')
plt.title('1. Distribution of Emission Factors (with Margins)')
plt.xlabel('kg CO2e / 2022 USD')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig("output/1_distribution_histogram.png", dpi=150)
plt.show()

# 2. Boxplot (log scale)
plt.figure(figsize=(10, 4))
sns.boxplot(data=df[num_cols], orient='h', palette='Set2')
plt.xscale('log')
plt.title('Boxplot (Log Scale): Spread & Outliers Across Columns')
plt.xlabel('kg CO2e / 2022 USD (Log Scale)')
plt.tight_layout()
plt.savefig("output/1_boxplot_log_scale.png", dpi=150)
plt.show()
