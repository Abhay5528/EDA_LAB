import pandas as pd

# Load the E6 MOSFET Id-Vds sweep data
df = pd.read_csv("MOSFET_ID_VDS.csv")

# Print column names
print("Columns:")
print(df.columns)

# Print number of rows and columns
print("\nShape:")
print(df.shape)

# Print statistical summary
print("\nDescription:")
print(df.describe())