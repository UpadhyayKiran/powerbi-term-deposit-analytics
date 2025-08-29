import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Copy the dataset into a new DataFrame
df = dataset.copy()

# Remove duplicates by considering 'Row_ID' and 'age' to retain uniqueness
df_unique = df[['ID', 'age']].drop_duplicates()

# Box plot to detect outliers
plt.figure(figsize=(8, 6))
sns.boxplot(x=df_unique['age'], color='lightblue')

# Adding labels and title
plt.title('Box Plot for Age Column')
plt.xlabel('Age')
plt.grid(True, linestyle='--', alpha=0.7)

# Show the plot
plt.tight_layout()
plt.show()
