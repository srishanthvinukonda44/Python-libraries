#Correlation
'''import pandas as pd

# Example DataFrame
data = {
    "Math": [90, 80, 70, 60, 50],
    "Science": [85, 78, 72, 65, 58],
    "English": [70, 75, 65, 60, 55]
}
df = pd.DataFrame(data)

print("Data:\n", df)

# Correlation matrix
print("\nCorrelation Matrix:\n", df.corr())'''



#Plotting
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Example DataFrame
data = {
    "Math": [90, 80, 70, 60, 50],
    "Science": [85, 78, 72, 65, 58],
    "English": [70, 75, 65, 60, 55]
}
df = pd.DataFrame(data)

# Compute correlation matrix
corr_matrix = df.corr()

# Plot heatmap
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", linewidths=0.5)

plt.title("Correlation Heatmap")
plt.show()

