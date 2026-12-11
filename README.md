# Supply Chain GHG Emission Factors – Data Visualization

Exploratory analysis of US supply chain greenhouse-gas emission factors
(kg CO2e per 2022 USD, by 2017 NAICS industry). The dataset has 1,016 rows after duplicates are removed.

## Files

| Script | Graphs |
|---|---|
| `graph1_distribution.py` | Histogram + KDE, Boxplot (log scale) |
| `graph2_relationships.py` | Correlation heatmap, Base vs. Margins regression plot |
| `graph3_sector_analysis.py` | Avg emission by NAICS sector, Top 10 industries, Sector share pie chart |

## Output

### 1. Distribution
![Histogram](output/1_distribution_histogram.png)
![Boxplot](output/1_boxplot_log_scale.png)

### 2. Relationships
![Correlation Heatmap](output/2_correlation_heatmap.png)
![Regression Plot](output/2_base_vs_margins_regplot.png)

### 3. Sector Analysis
![Average by Sector](output/3_avg_emission_by_sector.png)
![Top 10 Industries](output/3_top10_industries.png)
![Sector Share](output/3_sector_share_pie.png)

## How to run

```bash
pip install -r requirements.txt
python graph1_distribution.py
python graph2_relationships.py
python graph3_sector_analysis.py
```

Put `SupplyChain.csv` in the same folder as the scripts. The charts are saved to `output/`.
