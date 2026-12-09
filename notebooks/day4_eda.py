
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv("dataset/placement.csv")

# 2. First five rows
print("\nFIRST 5 ROWS")
print(df.head())

# 3. Dataset shape
print("\nDATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 4. Column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# 5. Dataset information
print("\nDATASET INFORMATION")
df.info()

# 6. Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# 7. Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 8. Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# 9. Placement status count
print("\nPLACEMENT STATUS")
print(df["status"].value_counts())

# 10. Average degree percentage
print("\nAVERAGE DEGREE PERCENTAGE")
print(df.groupby("status")["degree_p"].mean())

# 11. Average 10th, 12th and degree percentage
print("\nAVERAGE ACADEMIC PERCENTAGES")
print(df[["ssc_p", "hsc_p", "degree_p"]].mean())

# 12. Average salary of placed students
print("\nAVERAGE SALARY")
print(df[df["status"] == "Placed"]["salary"].mean())

# 13. Placement chart
df["status"].value_counts().plot(
    kind="bar",
    title="Placement Status"
)

plt.xlabel("Placement Status")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()

# 14. Degree percentage histogram
df["degree_p"].plot(
    kind="hist",
    bins=10,
    title="Degree Percentage Distribution"
)

plt.xlabel("Degree Percentage")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()


# 15. Work Experience vs Placement Status

workex_placement = pd.crosstab(df["workex"], df["status"])

print("\nWORK EXPERIENCE VS PLACEMENT")
print(workex_placement)

# Create bar chart
plt.figure(figsize=(7, 5))

workex_placement.plot(kind="bar")

# Add title and labels
plt.title("Work Experience vs Placement Status")
plt.xlabel("Work Experience")
plt.ylabel("Number of Students")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# 16. Specialisation vs Placement Status

specialisation_placement = pd.crosstab(
    df["specialisation"],
    df["status"]
)

print("\nSPECIALISATION VS PLACEMENT")
print(specialisation_placement)

# Create bar chart
specialisation_placement.plot(
    kind="bar",
    figsize=(7, 5)
)

plt.title("Specialisation vs Placement Status")
plt.xlabel("Specialisation")
plt.ylabel("Number of Students")

plt.xticks(rotation=0)
plt.legend(title="Placement Status")
plt.tight_layout()
plt.show()


# 17. Gender vs Placement Status

gender_placement = pd.crosstab(
    df["gender"],
    df["status"]
)

print("\nGENDER VS PLACEMENT")
print(gender_placement)

# Create bar chart
gender_placement.plot(
    kind="bar",
    figsize=(7, 5)
)

plt.title("Gender vs Placement Status")
plt.xlabel("Gender")
plt.ylabel("Number of Students")

plt.xticks(rotation=0)
plt.legend(title="Placement Status")
plt.tight_layout()
plt.show()


# 18. SSC Percentage vs Placement Status

ssc_placement = df.groupby("status")["ssc_p"].mean()

print("\nSSC PERCENTAGE VS PLACEMENT")
print(ssc_placement)

# Create bar chart
plt.figure(figsize=(7, 5))

ssc_placement.plot(kind="bar")

plt.title("Average SSC Percentage vs Placement Status")
plt.xlabel("Placement Status")
plt.ylabel("Average SSC Percentage")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# 19. HSC Percentage vs Placement Status

hsc_placement = df.groupby("status")["hsc_p"].mean()

print("\nHSC PERCENTAGE VS PLACEMENT")
print(hsc_placement)

# Create bar chart
plt.figure(figsize=(7, 5))

hsc_placement.plot(kind="bar")

plt.title("Average HSC Percentage vs Placement Status")
plt.xlabel("Placement Status")
plt.ylabel("Average HSC Percentage")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# 20. Degree Percentage vs Placement Status

degree_placement = df.groupby("status")["degree_p"].mean()

print("\nDEGREE PERCENTAGE VS PLACEMENT")
print(degree_placement)

# Create bar chart
plt.figure(figsize=(7, 5))

degree_placement.plot(kind="bar")

plt.title("Average Degree Percentage vs Placement Status")
plt.xlabel("Placement Status")
plt.ylabel("Average Degree Percentage")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# 21. Employability Test Percentage vs Placement Status

etest_placement = df.groupby("status")["etest_p"].mean()

print("\nE-TEST PERCENTAGE VS PLACEMENT")
print(etest_placement)

# Create bar chart
plt.figure(figsize=(7, 5))

etest_placement.plot(kind="bar")

plt.title("Average Employability Test Percentage vs Placement Status")
plt.xlabel("Placement Status")
plt.ylabel("Average E-Test Percentage")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# 22. MBA Percentage vs Placement Status

mba_placement = df.groupby("status")["mba_p"].mean()

print("\nMBA PERCENTAGE VS PLACEMENT")
print(mba_placement)

# Create bar chart
plt.figure(figsize=(7, 5))

mba_placement.plot(kind="bar")

plt.title("Average MBA Percentage vs Placement Status")
plt.xlabel("Placement Status")
plt.ylabel("Average MBA Percentage")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# 23. Salary Distribution

salary_data = df[df["status"] == "Placed"]["salary"]

print("\nSALARY STATISTICS")
print(salary_data.describe())

# Create histogram
plt.figure(figsize=(7, 5))

salary_data.plot(
    kind="hist",
    bins=10
)

plt.title("Salary Distribution of Placed Students")
plt.xlabel("Salary")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.show()


# 24. Correlation Analysis

correlation = df[
    ["ssc_p", "hsc_p", "degree_p", "etest_p", "mba_p", "salary"]
].corr()

print("\nCORRELATION MATRIX")
print(correlation)

# Create correlation heatmap
plt.figure(figsize=(8, 6))

plt.imshow(correlation, cmap="coolwarm", interpolation="nearest")

plt.colorbar()

plt.xticks(range(len(correlation.columns)), correlation.columns, rotation=45)
plt.yticks(range(len(correlation.columns)), correlation.columns)

plt.title("Correlation Analysis")
plt.tight_layout()
plt.show()
 

# 25. Prepare Data for Machine Learning

# Input features
X = df.drop(columns=["status", "salary"])

# Target variable
y = df["status"]

print("\nINPUT FEATURES")
print(X.head())

print("\nTARGET VARIABLE")
print(y.head())

print("\nINPUT DATA SHAPE")
print(X.shape)

print("\nTARGET DATA SHAPE")
print(y.shape)

print("\nFEATURE COLUMNS")
print(X.columns.tolist())
