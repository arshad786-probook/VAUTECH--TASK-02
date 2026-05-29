# VAUTECH IT SOLUTIONS – TASK 2

**Intern:** Md Arshad Ansari
**Intern ID:** VT26PP002
**Domain:** Python Programming
**Company:** VAUTECH IT SOLUTIONS
**Mentor:** Vishal Rajbhar

---

# Task 2: Data Cleaning Using Python

## Description

Data cleaning is the process of identifying and correcting incorrect, incomplete, duplicate, or improperly formatted data. It helps improve the quality and reliability of datasets for analysis and future applications.

In this task, Python libraries such as Pandas and NumPy were used to clean and preprocess raw data efficiently.

---

## Objectives

* Identify missing values
* Remove duplicate records
* Fix invalid or incorrect data
* Prepare dataset for analysis

---

## Tools Used

* Python
* Pandas
* NumPy
* PyCharm Community Edition 2024.3.1.1

---

## Dataset Information

**Dataset Type:** CSV Dataset
**Purpose:** Data Cleaning and Preprocessing
**Format:** CSV File

---

## Step 1: Import Required Libraries

```python
import pandas as pd
import numpy as np
```

![Screenshot](images/import_libraries.png)

---

## Step 2: Load Dataset

```python
data = pd.read_csv("dataset.csv")

print(data.head())
```

![Screenshot](images/load_dataset.png)

---

## Step 3: Identify Missing Values

```python
print(data.isnull().sum())
```

![Screenshot](images/missing_values.png)

---

## Step 4: Remove Duplicate Data

```python
data = data.drop_duplicates()

print(data)
```

![Screenshot](images/remove_duplicates.png)

---

## Step 5: Handle Missing Data

```python
data = data.dropna()

print(data)
```

![Screenshot](images/handle_missing.png)

---

## Step 6: Fix Incorrect Data

```python
data["Age"] = data["Age"].replace(0, np.nan)

print(data)
```

![Screenshot](images/fix_data.png)

---

## Step 7: Save Cleaned Dataset

```python
data.to_csv("cleaned_dataset.csv", index=False)

print("Cleaned dataset saved successfully.")
```

![Screenshot](images/save_dataset.png)

---

## Working Principle

Raw Data
↓
Identify Problems
↓
Handle Missing Values
↓
Remove Duplicates
↓
Fix Incorrect Data
↓
Clean Dataset

---

## Conclusion

In this task, raw data was successfully cleaned using Python. Missing values and duplicate records were handled properly, and incorrect data entries were fixed. The use of Pandas and NumPy helped improve the quality of the dataset and prepared it for further analysis and machine learning applications.

---
