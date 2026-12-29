import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Ananya", "Rahul", "Priya", "Kiran", "Sneha", "Arjun", "Divya", "Vikram"],
    "Branch": ["CSE", "ECE", "CSE", "MECH", "CSE", "ECE", "IT", "CSE"],
    "CGPA": [9.1, 8.2, 8.8, 7.5, 9.4, 7.9, 8.5, 8.0],
    "Placed": ["Yes", "Yes", "Yes", "No", "Yes", "No", "Yes", "Yes"],
    "Package_LPA": [12, 6, 10, 0, 15, 0, 8, 7]
}

df = pd.DataFrame(data)

print(df)
print("\nTotal Students:", len(df))
print("Placed Students:", len(df[df["Placed"] == "Yes"]))
print("Placement Percentage:", len(df[df["Placed"] == "Yes"]) / len(df) * 100)
print("Average Package:", df[df["Placed"] == "Yes"]["Package_LPA"].mean(), "LPA")
print("Highest Package:", df["Package_LPA"].max(), "LPA")

placed = df[df["Placed"] == "Yes"]
plt.bar(placed["Name"], placed["Package_LPA"], color="skyblue")
plt.title("Placed Students - Package in LPA")
plt.xlabel("Student Name")
plt.ylabel("Package (LPA)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
