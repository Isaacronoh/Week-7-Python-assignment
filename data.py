import pandas as pd

marks = {
    'Name': ['james', 'jack', 'harry', 'Matoo', 'Gracy'],
    'MATH': [78, 85, 62, 90, 55],
    'SCE': [65, 95, 80, 88, 76],
    'ENG': [72, 78, 88, 85, 80],
    'PHY': [80, 70, 75, 90, 85]
}

df = pd.DataFrame(marks)
df.to_csv("marks.csv", index=False)

print("Marks added successfully")


df = pd.read_csv("marks.csv")

print("The first 4 records of marks are:")
print(df.head(4))

print("\nDataset Information:")
print(df.info())



print("\nMissing Values:")
print(df.isnull().sum())

df_cleaned = df.dropna()
print("\nRectified Data:")
print(df_cleaned)

print("\nSummary:")
print(df.describe())

