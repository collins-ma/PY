import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset
data = {
    'Employee': ['Alice', 'Bob', 'Charlie', 'Diana', 'Evan'],
    'Suspicious_Events': [5, 2, 9, 1, 6]
}

df = pd.DataFrame(data)

# Plot column chart
plt.figure(figsize=(8,6))
plt.bar(df['Employee'], df['Suspicious_Events'], color='skyblue', edgecolor='black')
plt.title("Number of Suspicious Events per Employee")
plt.xlabel("Employee")
plt.ylabel("Suspicious Events")
plt.show()
