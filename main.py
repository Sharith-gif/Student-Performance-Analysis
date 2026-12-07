
import pandas as pd
import matplotlib.pyplot as plt
#Data Analysis
# Load dataset
df = pd.read_csv("student_performance.csv")

# Remove duplicate records
df = df.drop_duplicates()

# Calculate average marks
average_marks = df["Marks"].mean()

# Find highest marks
highest_marks = df["Marks"].max()

# Find lowest marks
lowest_marks = df["Marks"].min()

# Calculate average attendance
average_attendance = df["Attendance"].mean()

# Find student with highest marks
top_student = df.loc[df["Marks"].idxmax()]

# Calculate passed and failed students
passed = (df["Marks"] >= 50).sum()
failed = (df["Marks"] < 50).sum()

# Display results
print("STUDENT PERFORMANCE ANALYSIS")

print("Average Marks:", round(average_marks, 2))
print("Highest Marks:", highest_marks)
print("Lowest Marks:", lowest_marks)
print("Average Attendance:", round(average_attendance, 2))

print("\nTOP PERFORMING STUDENT")
print(top_student)

print("\nPASS AND FAIL ANALYSIS")
print("Passed Students:", passed)
print("Failed Students:", failed)

#Data Visualization
# Create bar chart
plt.figure(figsize=(10, 5))

plt.bar(df["Student_ID"], df["Marks"])

plt.title("Student Performance Analysis")
plt.xlabel("Student ID")
plt.ylabel("Marks")

plt.xticks(rotation=45)

plt.tight_layout()

# Save graph
plt.savefig("student_marks.png")

# Display graph
plt.show()
