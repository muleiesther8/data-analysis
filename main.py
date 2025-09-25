import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

try:
    df = sns.load_dataset("iris")

    print("🔹 First 5 rows of dataset:")
    print(df.head())

    print("\n🔹 Dataset Info:")
    print(df.info())

    print("\n🔹 Missing values per column:")
    print(df.isnull().sum())

    df = df.dropna()

except FileNotFoundError:
    print("❌ Dataset file not found. Please check your path.")


print("\n🔹 Statistical Summary:")
print(df.describe())

grouped = df.groupby("species").mean(numeric_only=True)
print("\n🔹 Mean values by Species:")
print(grouped)

print("\n📌 Observation: Setosa flowers generally have the smallest petal length and width, "
      "while Virginica flowers have the largest.")


sns.set_style("whitegrid")

plt.figure(figsize=(8,5))
df["sepal_length"].cumsum().plot(kind="line", color="blue")
plt.title("Line Chart - Cumulative Sepal Length")
plt.xlabel("Index")
plt.ylabel("Cumulative Sepal Length")
plt.show()

plt.figure(figsize=(8,5))
df.groupby("species")["petal_length"].mean().plot(kind="bar", color=["red","green","blue"])
plt.title("Bar Chart - Avg Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Avg Petal Length")
plt.show()

plt.figure(figsize=(8,5))
plt.hist(df["sepal_width"], bins=20, color="purple", edgecolor="black")
plt.title("Histogram - Sepal Width Distribution")
plt.xlabel("Sepal Width")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(8,5))
plt.scatter(df["sepal_length"], df["petal_length"], c="orange", alpha=0.7, edgecolors="black")
plt.title("Scatter Plot - Sepal Length vs Petal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Petal Length")
plt.show()

print("\n✅ Assignment Completed: Data loaded, analyzed, and visualized successfully!")
