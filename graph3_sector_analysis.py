"""
Graph 3 - Sector & Industry Analysis
Outputs:
  output/3_avg_emission_by_sector.png
  output/3_top10_industries.png
  output/3_sector_share_pie.png
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("output", exist_ok=True)

df = pd.read_csv("SupplyChain.csv").drop_duplicates()
df['NAICS_Sector'] = df['2017 NAICS Code'].astype(str).str[:2]

# 5. Average emission factor by 2-digit NAICS sector
sector_avg = (df.groupby('NAICS_Sector')['Supply Chain Emission Factors with Margins']
                .mean().sort_values(ascending=False))

plt.figure(figsize=(10, 5))
sns.barplot(x=sector_avg.index, y=sector_avg.values, hue=sector_avg.index,
            palette='viridis', legend=False)
plt.title('5. Average Emission Factor by 2-Digit NAICS Sector')
plt.xlabel('2-Digit NAICS Sector')
plt.ylabel('Avg kg CO2e / 2022 USD')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/3_avg_emission_by_sector.png", dpi=150)
plt.show()

# 6. Top 10 highest-emitting industries
top_10 = df.nlargest(10, 'Supply Chain Emission Factors with Margins')

plt.figure(figsize=(10, 6))
sns.barplot(
    data=top_10,
    y='2017 NAICS Title',
    x='Supply Chain Emission Factors with Margins',
    hue='2017 NAICS Title',
    palette='magma',
    legend=False
)
plt.title('6. Top 10 Highest-Emitting Industries')
plt.xlabel('kg CO2e / 2022 USD')
plt.ylabel('')
plt.tight_layout()
plt.savefig("output/3_top10_industries.png", dpi=150)
plt.show()

# 7. Share of total emission factors by sector (pie)
sector_names = {
    '11': 'Agriculture (11)',
    '21': 'Mining & Oil/Gas (21)',
    '22': 'Utilities (22)',
    '31': 'Food & Textile Mfg (31)',
    '32': 'Chemical & Material Mfg (32)',
    '33': 'Metal & Machinery Mfg (33)',
    '48': 'Transportation (48)'
}

sector_totals = (df.groupby('NAICS_Sector')['Supply Chain Emission Factors with Margins']
                   .sum().sort_values(ascending=False))
top_6 = sector_totals.head(6)
other = pd.Series({'Other Sectors': sector_totals.iloc[6:].sum()})
pie_data = pd.concat([top_6, other])
labels = [sector_names.get(idx, f"Sector {idx}") for idx in pie_data.index]

plt.figure(figsize=(8, 8))
plt.pie(pie_data.values, labels=labels, autopct='%1.1f%%', startangle=140,
        colors=sns.color_palette('pastel'))
plt.title('Share of Total Supply Chain Emission Factors by Sector')
plt.tight_layout()
plt.savefig("output/3_sector_share_pie.png", dpi=150)
plt.show()
