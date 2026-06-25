import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Create sample data (normal distribution)
np.random.seed(42)
data = np.random.normal(loc=100, scale=15, size=500)

# Create DataFrame
df = pd.DataFrame({'values': data})

# Create histogram plot
plt.figure(figsize=(10, 6))

plt.hist(df['values'], bins=30, color='steelblue', edgecolor='black', linewidth=1.5, alpha=0.8)

# Add mean and median lines
mean_val = df['values'].mean()
median_val = df['values'].median()

plt.axvline(mean_val, color='red', linestyle='--', linewidth=2.5, label=f'Mean: {mean_val:.2f}')
plt.axvline(median_val, color='green', linestyle='--', linewidth=2.5, label=f'Median: {median_val:.2f}')

plt.xlabel('Values', fontsize=12, fontweight='bold')
plt.ylabel('Frequency', fontsize=12, fontweight='bold')
plt.title('Histogram Distribution', fontsize=14, fontweight='bold')
plt.legend(loc='best', fontsize=10)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()

# Display the plot
plt.show()
