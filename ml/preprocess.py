
# 1. Import Libraries
import pandas as pd
from sklearn.preprocessing import LabelEncoder

# 2. Load Dataset
df = pd.read_csv("dataset/placement.csv")

print("DATASET LOADED SUCCESSFULLY")
print(df.head())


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


# 26. Categorical Data Encoding

# Copy input features
X_encoded = X.copy()

# Identify categorical columns
categorical_columns = X_encoded.select_dtypes(
    include=["object", "category"]
).columns

# Apply Label Encoding
for column in categorical_columns:
    le = LabelEncoder()
    X_encoded[column] = le.fit_transform(X_encoded[column].astype(str))

print("\nENCODED DATA")
print(X_encoded.head())

print("\nENCODED DATA TYPES")
print(X_encoded.dtypes)

print("\nFINAL INPUT SHAPE")
print(X_encoded.shape)

print("\nDATA PREPROCESSING COMPLETED SUCCESSFULLY!")


# 27. Train-Test Split

from sklearn.model_selection import train_test_split

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X_encoded,
    y,
    test_size=0.20,
    random_state=42
)

# Display training and testing data
print("\nTRAINING DATA SHAPE")
print(X_train.shape)

print("\nTESTING DATA SHAPE")
print(X_test.shape)

print("\nTRAINING TARGET SHAPE")
print(y_train.shape)

print("\nTESTING TARGET SHAPE")
print(y_test.shape)

print("\nTRAIN-TEST SPLIT COMPLETED SUCCESSFULLY!")
