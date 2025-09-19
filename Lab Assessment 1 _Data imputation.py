import pandas as pd
import matplotlib.pyplot as plt
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer

#Lord Dataset
df = pd.read_excel("sebokeng_data spreadsheet.xlsx", sheet_name="lecture 2_data")


# Summary statistics before imputation
print("\n=== Summary statistics Before Imputation ===")
summary_stats = df.describe(percentiles=[0.25, 0.75]).T
summary_stats = summary_stats[['mean', '50%', '25%', '75%', 'min', 'max']]
summary_stats.columns = ['Mean', 'Median', 'P25', 'P75', 'Min', 'Max']
print(summary_stats)

# Missing before data summary
print("\n=== Missing before data summary ===")
missing_counts = df.isnull().sum()
missing_percent = (missing_counts / len(df)) * 100
missing_summary = pd.DataFrame({
    'Missing Values': missing_counts,
    '% Missing': missing_percent
})
print(missing_summary)

# Plot time-series before imputation
plt.figure(figsize=(12, 6))
for col in df.columns:
    plt.plot(df.index, df[col], label=col, alpha=0.7)
plt.title('Time-Series Before Imputation')
plt.xlabel('Index')
plt.ylabel('Concentration (µg/m³)')
plt.legend()
plt.show()

#MULTIVARIATE IMPUTATION

imputer = IterativeImputer(random_state=42)
df_imputed = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)

#Summary statistics after imputation
print("\n=== Summary statistics after Imputation ===")
after_summary = df_imputed.describe(percentiles=[0.25, 0.75]).T
after_summary = after_summary[['mean', '50%', '25%', '75%', 'min', 'max']]
after_summary.columns = ['Mean', 'Median', 'P25', 'P75', 'Min', 'Max']
print(after_summary)

#Missing data summary after imputation
print("\n=== Missing data summary after Imputation ===")
missing_counts_after = df_imputed.isnull().sum()
missing_percent_after = (missing_counts_after / len(df_imputed)) * 100
missing_summary_after = pd.DataFrame({
    'Missing Values': missing_counts_after,
    '% Missing': missing_percent_after
})
print(missing_summary_after)


# Plot time-series after imputation
plt.figure(figsize=(12, 6))
for col in df_imputed.columns:
    plt.plot(df_imputed.index, df_imputed[col], label=col, alpha=0.7)
plt.title('Time-Series After Imputation')
plt.xlabel('Index')
plt.ylabel('Concentration (µg/m³)')
plt.legend()
plt.show()
