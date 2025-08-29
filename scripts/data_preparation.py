import pandas as pd
import numpy as np

# Step 1: Copy the dataset
df = dataset.copy()

# Step 2: Replace "unknown" with NaN for easier handling
df.replace("unknown", np.nan, inplace=True)

# Step 3: Fill missing numeric values with mean
numeric_cols = df.select_dtypes(include=np.number).columns

for col in numeric_cols:
    if df[col].isnull().sum() > 0:
        df[col].fillna(df[col].mean(), inplace=True)

# Step 4: Fill missing categorical values with mode
categorical_cols = df.select_dtypes(include="object").columns

for col in categorical_cols:
    if df[col].isnull().sum() > 0:
        mode = df[col].mode()
        if not mode.empty:
            df[col].fillna(mode[0], inplace=True)

# Step 5: Output the cleaned DataFrame
df
