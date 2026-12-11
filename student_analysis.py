import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("student_performance.csv")

# 2. Check the dataset
print("STUDENT DATA")
print(df)
print("\nDATASET INFORMATION")
print(df.info())
print("\nMISSING VALUES")
print(df.isnull().sum())

# 3. Calculate average marks (missing subject marks are ignored)
subjects = ["Maths", "Science", "English"]
df["Average"] = df[subjects].mean(axis=1)

# 4. Assign grades
def calculate_grade(avg):
    if pd.isna(avg):
        return "Not Available"
    elif avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Average"].apply(calculate_grade)

# 5. Create a pass/fail result (average >= 40 is Pass)
df["Result"] = np.where(df["Average"] >= 40, "Pass", "Fail")

print("\nSTUDENT PERFORMANCE SUMMARY")
print(df[["Student_ID", "Name", "Average", "Grade", "Result"]].round(2))

# 6. Overall statistics
print("\nOVERALL STATISTICS")
print(df[subjects + ["Average"]].describe().round(2))
print("\nGRADE COUNT")
print(df["Grade"].value_counts())

# 7. Visualizations
plt.figure(figsize=(10, 5))
plt.bar(df["Name"], df["Average"])
plt.title("Average Marks by Student")
plt.xlabel("Student")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("average_marks.png")
plt.show()

grade_counts = df["Grade"].value_counts().sort_index()
plt.figure(figsize=(7, 5))
plt.bar(grade_counts.index, grade_counts.values)
plt.title("Number of Students in Each Grade")
plt.xlabel("Grade")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("grade_distribution.png")
plt.show()

subject_averages = df[subjects].mean()
plt.figure(figsize=(7, 5))
plt.bar(subject_averages.index, subject_averages.values)
plt.title("Average Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("subject_averages.png")
plt.show()

# 8. Save the completed analysis
df.to_csv("student_performance_analysis.csv", index=False)
print("\nAnalysis saved as student_performance_analysis.csv")
