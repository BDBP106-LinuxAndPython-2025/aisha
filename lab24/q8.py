import numpy
import pandas as pd
df = pd.read_csv('diabetes.csv')

# (i)
print("Column names:", df.columns.tolist())

# (ii) Print the first 10 rows
print("\nFirst 10 rows:\n", df.head(10))

# (iii) Print the mean of the BloodPressure column
print("\nMean BloodPressure:", df['BloodPressure'].mean())

# (iv) Print the first 4 rows of columns 3, 4, 5 (indexing starts from 0)
print("\nFirst 4 rows of columns 3, 4, 5:\n", df.iloc[:4, 2:5])

# (v)
df['NormalizedBP'] = (df['BloodPressure'] - df['BloodPressure'].min()) / \
                     (df['BloodPressure'].max() - df['BloodPressure'].min())
print("\nDataFrame with NormalizedBP:\n", df.head())
