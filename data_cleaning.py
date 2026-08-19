import pandas as pd

# 1. Load the dataset
df = pd.read_csv("messy_student_data.csv")

print("ORIGINAL DATA")
print(df)

# 2. Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# 3. Check duplicates
print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# 4. Standardize Department names
df["Department"] = df["Department"].astype(str).str.strip().str.lower()

df["Department"] = df["Department"].replace({
    "mechanical": "Mechanical",
    "mech": "Mechanical"
})

# 5. Convert Attendance to numeric
df["Attendance"] = (
    df["Attendance"]
    .astype(str)
    .str.replace("%", "", regex=False)
    .replace("None", pd.NA)
)

df["Attendance"] = pd.to_numeric(
    df["Attendance"],
    errors="coerce"
)

# 6. Convert Age and Marks to numeric
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")

# 7. Remove duplicate Student IDs
df = df.drop_duplicates(
    subset=["Student_ID"],
    keep="first"
)

# 8. Handle missing values using median
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Marks"] = df["Marks"].fillna(df["Marks"].median())
df["Attendance"] = df["Attendance"].fillna(
    df["Attendance"].median()
)

# 9. Convert values to integer
df["Age"] = df["Age"].round().astype(int)
df["Marks"] = df["Marks"].round().astype(int)
df["Attendance"] = df["Attendance"].round().astype(int)

# 10. Final validation
print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

print("\nDUPLICATES AFTER CLEANING:")
print(df.duplicated(subset=["Student_ID"]).sum())

print("\nCLEANED DATA:")
print(df)

# 11. Save cleaned dataset
df.to_csv(
    "cleaned_student_data.csv",
    index=False
)

print("\nCleaning completed successfully!")
print("Cleaned file saved as cleaned_student_data.csv")