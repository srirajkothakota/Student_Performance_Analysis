
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load student dataset
data = pd.read_csv("student_data.csv")

print("STUDENT PERFORMANCE ANALYSIS")
print("-----------------------------")

# Step 2: Display student data
print("\nStudent Details:")
print(data)

# Step 3: Calculate total marks
data["Total"] = data["Maths"] + data["Science"] + data["English"]

# Step 4: Calculate average marks
data["Average"] = data["Total"] / 3

# Step 5: Find student results
data["Result"] = data["Average"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

# Step 6: Display analysis
print("\nFinal Student Performance:")
print(data)

# Step 7: Find topper
topper = data.loc[data["Total"].idxmax()]

print("\nTopper:")
print(topper["Name"])
print("Total Marks:", topper["Total"])

# Step 8: Subject averages
print("\nSubject Averages:")
print(data[["Maths", "Science", "English"]].mean())

# Step 9: Create chart
data.plot(
    x="Name",
    y=["Maths", "Science", "English"],
    kind="bar"
)

plt.title("Student Performance Analysis")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()
