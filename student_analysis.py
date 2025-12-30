import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Amit", "Riya", "Rahul", "Pooja", "Neha"],
    "Marks": [78, 85, 62, 91, 55]
}

df = pd.DataFrame(data)

print("Student Data")
print(df)

average = df["Marks"].mean()
print("Average Marks:", average)

topper = df.loc[df["Marks"].idxmax()]
print("Top Performer:")
print(topper)

plt.bar(df["Name"], df["Marks"])
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Performance")
plt.show()