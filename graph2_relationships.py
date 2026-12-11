"""
Graph 2 - Relationships Between Emission Factor Columns
Outputs:
  output/2_correlation_heatmap.png
  output/2_base_vs_margins_regplot.png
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

# 3. Correlation heatmap
plt.figure(figsize=(7, 5))
corr_matrix = df[num_cols].corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title('3. Correlation Matrix Heatmap')
plt.tight_layout()
plt.savefig("output/2_correlation_heatmap.png", dpi=150)
plt.show()

# 4. Scatter + regression line
plt.figure(figsize=(8, 5))
sns.regplot(
    data=df[df['Supply Chain Emission Factors without Margins'] < 1.2],
    x='Supply Chain Emission Factors without Margins',
    y='Margins of Supply Chain Emission Factors',
    scatter_kws={'alpha': 0.5, 'color': 'pink'},
    line_kws={'color': 'red'}
)
plt.title('4. Base Emissions vs. Margins (Core Industries + Trendline)')
plt.xlabel('Without Margins (kg CO2e / 2022 USD)')
plt.ylabel('Margins (kg CO2e / 2022 USD)')
plt.tight_layout()
plt.savefig("output/2_base_vs_margins_regplot.png", dpi=150)
plt.show()
