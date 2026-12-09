
import numpy as np

# Student information
students = np.array([
    [7.5, 80, 2],
    [8.2, 90, 3],
    [6.8, 65, 1],
    [9.1, 95, 4],
    [7.9, 75, 2]
])

# Columns: CGPA, Aptitude Score, Projects

print("STUDENT PERFORMANCE ANALYSIS")

print("\nAll Student Records:")
print(students)

# Calculate average CGPA
cgpa = students[:, 0]
print("\nAverage CGPA:", np.mean(cgpa))

# Calculate average aptitude
aptitude = students[:, 1]
print("Average Aptitude:", np.mean(aptitude))

# Find highest CGPA
print("Highest CGPA:", np.max(cgpa))

# Find lowest CGPA
print("Lowest CGPA:", np.min(cgpa))

# Find students with CGPA above 8
print("\nStudents with CGPA above 8:")
print(students[students[:, 0] > 8])

# Find students with aptitude above 80
print("\nStudents with Aptitude above 80:")
print(students[students[:, 1] > 80])

print("\nTotal Students:", students.shape[0])
