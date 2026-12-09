import pandas as pd

# Create student data
data = {
    "Name": ["Rahul", "Priya", "Aman", "Sneha", "Karan"],
    "CGPA": [8.5, 7.2, 9.1, 8.0, 6.8],
    "Aptitude": [85, 65, 90, 78, 55],
    "Internship": ["Yes", "No", "Yes", "Yes", "No"],
    "Placement": ["Yes", "No", "Yes", "Yes", "No"]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display complete data
print(df)

# Display first 3 rows
print(df.head(3))

# Display dataset information
print(df.info())

# Display statistical summary
print(df.describe())
print(df["CGPA"])
print(df[["Name", "CGPA", "Placement"]])
print(df[df["CGPA"] > 8])
print(df["Placement"].value_counts())
print("Average CGPA:", df["CGPA"].mean())
print(df.isnull().sum())