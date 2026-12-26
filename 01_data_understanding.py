
import pandas as pd
from pathlib import Path

# CSV file location
file_path = Path("data/raw/NYC_311.csv.csv")

# Check file
if not file_path.exists():
    raise FileNotFoundError("Dataset not found!")

print("Dataset found successfully!")

# Read first 100,000 records
df = pd.read_csv(file_path, nrows=100000)

print("\nDataset Shape:")
print(df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum().sort_values(ascending=False))

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nDataset Information:")
df.info()


# Detailed Data Quality Analysis

print("\n--- DATA QUALITY CHECK ---")

# Missing percentage
missing = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (
        df.isnull().sum() / len(df) * 100
    )
})

print("\nMissing Value Report:")
print(missing[missing["Missing_Count"] > 0])

# Unique values
print("\nUnique Values:")
print(df.nunique())

# Status distribution
print("\nRequest Status:")
print(df["status"].value_counts())

# Borough distribution
print("\nBorough Distribution:")
print(df["borough"].value_counts())

# Duplicate unique keys
print("\nDuplicate Unique Keys:")
print(df["unique_key"].duplicated().sum())



# Additional Data Validation

# Convert dates temporarily for checking
df["created_date"] = pd.to_datetime(
    df["created_date"], errors="coerce"
)

df["closed_date"] = pd.to_datetime(
    df["closed_date"], errors="coerce"
)

print("\n--- STATUS vs CLOSED DATE ---")

print(pd.crosstab(
    df["status"],
    df["closed_date"].isna(),
    rownames=["Status"],
    colnames=["Closed Date Missing"]
))

# Check invalid date sequence
invalid_dates = df[
    (df["closed_date"].notna()) &
    (df["closed_date"] < df["created_date"])
]

print("\nInvalid Date Sequences:", len(invalid_dates))

# Date range
print("\nCreated Date Range:")
print(df["created_date"].min())
print(df["created_date"].max())

# Complaint categories
print("\nComplaint Types:")
print(df["complaint_type"].value_counts())

# Check unspecified values
print("\nUnspecified Values:")
print((df == "Unspecified").sum())

