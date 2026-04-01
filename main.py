import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("students.csv")

# -------------------------------
# Data Cleaning
# -------------------------------

df["marks"] = df["marks"].fillna(df["marks"].mean())
df["attendance"] = df["attendance"].fillna(df["attendance"].mean())

# -------------------------------
# Data Analysis
# -------------------------------

# Average marks per branch
average_branch = df.groupby("branch")["marks"].mean()

# Students with low attendance
low_attendance = df[df["attendance"] < 75]

# Top 5 students by marks
top_scorers = df.sort_values("marks", ascending=False).head(5)

# Correlation
correlation = df["marks"].corr(df["attendance"])

# -------------------------------
# Output
# -------------------------------

print("Average marks per branch:\n", average_branch)
print("\nStudents with low attendance:\n", low_attendance)
print("\nTop 5 students by marks:\n", top_scorers)
print("\nCorrelation between marks and attendance:", correlation)

# -------------------------------
# Visualization
# -------------------------------

avg_df = average_branch.reset_index()

avg_df.plot(x="branch", y="marks", kind="bar", title="Average Marks by Branch")
plt.show()

df.plot(x="attendance", y="marks", kind="scatter", title="Marks vs Attendance")
plt.show()