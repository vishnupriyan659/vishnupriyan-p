import pandas as pd

# Load dataset
df = pd.read_csv("Titanic-Dataset.csv")

# Show first 5 rows
print("First 5 rows of dataset:")
print(df.head())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Fill missing age values with average
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Fill missing Embarked values
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])


df.rename(columns={"Sex": "Gender"}, inplace=True)

# Save cleaned dataset
df.to_csv("cleaned_titanic.csv", index=False)

print("\nData Cleaning Completed!")
print("Cleaned file saved as cleaned_titanic.csv")