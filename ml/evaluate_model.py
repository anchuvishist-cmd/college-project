
import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# Load Dataset
df = pd.read_csv("dataset/placement.csv")

# Separate Features and Target
X = df.drop(columns=["status", "salary"])
y = df["status"]

# Encode Categorical Features
for column in X.select_dtypes(include="object").columns:
    le = LabelEncoder()
    X[column] = le.fit_transform(X[column].astype(str))

# Encode Target
target_encoder = LabelEncoder()
y = target_encoder.fit_transform(y)

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# Load Trained Model
with open("models/placement_model.pkl", "rb") as file:
    model = pickle.load(file)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
print("MODEL ACCURACY:")
print(accuracy_score(y_test, y_pred) * 100, "%")

# Confusion Matrix
print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred))

# Classification Report
print("\nCLASSIFICATION REPORT:")
print(classification_report(
    y_test,
    y_pred,
    target_names=target_encoder.classes_
))

print("\nMODEL EVALUATION COMPLETED!")
