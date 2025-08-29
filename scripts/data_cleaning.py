import pandas as pd
import numpy as np

# Step 1: Replace "unknown" with NaN for easier handling
dataset.replace("unknown", np.nan, inplace=True)

# Step 2: Fill missing numeric values with mean
numeric_cols = dataset.select_dtypes(include=np.number).columns

for col in numeric_cols:
    if dataset[col].isnull().sum() > 0:
        dataset[col].fillna(dataset[col].mean(), inplace=True)

# Step 3: Fill missing categorical values with mode
categorical_cols = dataset.select_dtypes(include="object").columns

for col in categorical_cols:
    if dataset[col].isnull().sum() > 0:
        mode = dataset[col].mode()
        if not mode.empty:
            dataset[col].fillna(mode[0], inplace=True)

# Output cleaned dataset
dataset
