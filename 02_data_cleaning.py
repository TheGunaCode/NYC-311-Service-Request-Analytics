
import pandas as pd
from pathlib import Path

# 1. Set project paths
PROJECT_DIR = Path(__file__).resolve().parent

RAW_FILE = PROJECT_DIR / "data" / "raw" / "NYC_311.csv.csv"
CLEANED_DIR = PROJECT_DIR / "data" / "cleaned"
CLEANED_FILE = CLEANED_DIR / "NYC_311_Cleaned.csv"

# 2. Load raw dataset
print("Loading NYC 311 dataset...")

df = pd.read_csv(
    RAW_FILE,
    dtype={"incident_zip": "string"}
)

print("Original dataset shape:", df.shape)

# 3. Remove duplicate records using unique_key
df = df.drop_duplicates(subset=["unique_key"], keep="first")

# 4. Standardize text columns
text_columns = [
    "agency",
    "agency_name",
    "complaint_type",
    "descriptor",
    "borough",
    "status",
    "city"
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip().str.upper()
    df[col] = df[col].replace("", pd.NA)

# 5. Convert date columns
df["created_date"] = pd.to_datetime(
    df["created_date"], errors="coerce", format="mixed"
)

df["closed_date"] = pd.to_datetime(
    df["closed_date"], errors="coerce", format="mixed"
)

# 6. Clean ZIP codes
df["incident_zip"] = (
    df["incident_zip"]
    .str.strip()
    .str.replace(r"\.0$", "", regex=True)
)

df["incident_zip"] = df["incident_zip"].where(
    df["incident_zip"].str.fullmatch(r"\d{5}", na=False),
    pd.NA
)

# 7. Calculate complaint resolution time in hours
df["resolution_hours"] = (
    df["closed_date"] - df["created_date"]
).dt.total_seconds() / 3600

# Negative resolution times are invalid
df.loc[df["resolution_hours"] < 0, "resolution_hours"] = pd.NA

# 8. Create data quality indicators
df["invalid_created_date"] = df["created_date"].isna()

df["invalid_resolution_time"] = (
    df["closed_date"].notna()
    & df["created_date"].notna()
    & (df["closed_date"] < df["created_date"])
)

# 9. Check missing values
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# 10. Check final dataset
print("\nCleaned dataset shape:", df.shape)

print("\nFirst five cleaned records:")
print(df.head())

# 11. Export cleaned dataset
CLEANED_DIR.mkdir(parents=True, exist_ok=True)

df.to_csv(CLEANED_FILE, index=False)

print("\nFINAL DATA QUALITY REPORT")

print("Total records:", len(df))

print("Duplicate IDs:",
      df["unique_key"].duplicated().sum())

print("Missing values:")
print(df.isnull().sum())

print("Invalid created dates:",
      df["invalid_created_date"].sum())

print("Invalid resolution times:",
      df["invalid_resolution_time"].sum())

print("\nCleaning completed successfully!")
print("Cleaned file saved at:")
print(CLEANED_FILE)
