
import pandas as pd
import pickle

# Load dataset
df = pd.read_csv("dataset/placement.csv")

# Load model
with open("models/placement_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load feature encoders
with open("models/encoders.pkl", "rb") as file:
    encoders = pickle.load(file)

# Load target encoder
with open("models/target_encoder.pkl", "rb") as file:
    target_encoder = pickle.load(file)

# Select one student from dataset
student = df.drop(columns=["status", "salary"]).iloc[[0]].copy()

# Encode categorical values
for column, encoder in encoders.items():
    student[column] = encoder.transform(
        student[column].astype(str)
    )

# Predict placement
prediction = model.predict(student)

# Convert prediction into original label
result = target_encoder.inverse_transform(prediction)

print("STUDENT DETAILS:")
print(df.iloc[0].drop(["status", "salary"]))

print("\nPLACEMENT PREDICTION:")
print(result[0])
