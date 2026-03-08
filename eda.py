import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("students.csv")

print("Dataset:")
print(data)

print("\nInfo:")
print(data.info())

print("\nStatistics:")
print(data.describe())

print("\nMissing Values:")
print(data.isnull().sum())

data.plot(kind="bar")
plt.title("Student Marks Comparison")
plt.show()

sns.heatmap(data.corr(numeric_only=True), annot=True)
plt.title("Correlation Between Subjects")
plt.show()

sns.boxplot(data=data)
plt.title("Detecting Outliers")
plt.show()