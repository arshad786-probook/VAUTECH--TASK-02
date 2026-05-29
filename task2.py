import pandas as pd
import numpy as np

# Load Dataset
df = pd.read_csv('employee_data.csv')

# Display Original Data
print("Original Dataset:")
print(df)

# Check Missing Values
print("\n Missing Values:")
print(df.isnull().sum())

# Fill Missing Age Values
df['Age'] = df['Age'].fillna(df['Age'].mean())

# Remove Duplicate Rows
df.drop_duplicates(inplace=True)

# Fix Negative Salary
df['Salary'] = df['Salary'].abs()

# Remove Spaces
df['Name'] = df['Name'].str.strip()

# Convert Age to Integer
df['Age'] = df['Age'].astype(int)

# Verify cleaned data
print("\n Cleaned Dataset:")
print(df)

# Save Cleaned Dataset
df.to_csv('cleaned_employee_data.csv', index=False)

print("\n Data Cleaning Completed Successfully!")


