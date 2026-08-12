import pandas as pd

# Load the student dataset
df = pd.read_csv("students.csv")

print("===== STUDENT PERFORMANCE ANALYSIS =====")

# Display complete dataset
print("\n===== STUDENT DATA =====")
print(df)

# 1. Calculate average marks
df["Average_Marks"] = df[["Maths", "Science", "English"]].mean(axis=1)

# 2. Calculate total marks
df["Total_Marks"] = df[["Maths", "Science", "English"]].sum(axis=1)

# 3. Find the highest performer
highest_performer = df.loc[df["Average_Marks"].idxmax()]

print("\n===== HIGHEST PERFORMER =====")
print(highest_performer[["Name", "Department", "Average_Marks"]])

# 4. Find average marks by department
department_average = df.groupby("Department")[
    ["Maths", "Science", "English", "Average_Marks"]
].mean()

print("\n===== AVERAGE MARKS BY DEPARTMENT =====")
print(department_average)

# 5. Find average attendance
print("\n===== AVERAGE ATTENDANCE =====")
print(f"{df['Attendance'].mean():.2f}%")

# 6. Find students with attendance above 90%
high_attendance = df[df["Attendance"] > 90]

print("\n===== STUDENTS WITH ATTENDANCE ABOVE 90% =====")
print(high_attendance[["Name", "Department", "Attendance"]])

# 7. Find students with average marks above 85
high_performers = df[df["Average_Marks"] > 85]

print("\n===== STUDENTS WITH AVERAGE MARKS ABOVE 85 =====")
print(high_performers[["Name", "Department", "Average_Marks"]])

# 8. Sort students by average marks
ranking = df.sort_values(
    "Average_Marks",
    ascending=False
)

print("\n===== STUDENT PERFORMANCE RANKING =====")
print(ranking[["Name", "Department", "Average_Marks"]])

# 9. Save the analyzed data
df.to_csv("student_performance_analysis.csv", index=False)

print("\nAnalyzed data saved as 'student_performance_analysis.csv'");
