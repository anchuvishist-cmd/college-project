import numpy as np

print("NumPy version:", np.__version__)

cgpa = np.array([7.5, 8.2, 6.8, 9.1, 7.9])

print(cgpa)
print(type(cgpa))

cgpa = np.array([7.5, 8.2, 6.8, 9.1, 7.9])

print("Original CGPA:", cgpa)
print("After adding 1:", cgpa + 1)
print("After subtracting 1:", cgpa - 1)
print("After multiplying by 2:", cgpa * 2)

print("Sum:", np.sum(cgpa))
print("Average:", np.mean(cgpa))
print("Maximum:", np.max(cgpa))
print("Minimum:", np.min(cgpa))
print("Standard Deviation:", np.std(cgpa))
print(cgpa[0])
print(cgpa[2])
print(cgpa[-1])

print(cgpa[0:3])

selected_students = cgpa[cgpa > 8]

print(selected_students)
students = np.array([
    [1,7.5, 80, 2],
    [2,8.2, 90, 3],
    [3,6.8, 65, 1],
    [4,9.1, 95, 4]
])

print(students)
print("Shape:", students.shape)
print("Rows:", students.shape[0])
print("Columns:", students.shape[1])

print(np.zeros(5))
print(np.ones(5))
print(np.arange(1, 11))

numbers = np.array([10, 20, 30, 40, 50])

print(np.median(numbers))
print(numbers.reshape(5, 1))