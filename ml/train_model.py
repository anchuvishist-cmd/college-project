
# 1. Import Libraries

import pandas as pd
import pickle
import os

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# 2. Load Dataset

df = pd.read_csv("dataset/placement.csv")

# 3. Separate Input and Output

X = df.drop(columns=["status", "salary"])
y = df["status"]

# 4. Encode Categorical Columns

X_encoded = X.copy()

encoders = {}

for column in X_encoded.select_dtypes(include="object").columns:
    le = LabelEncoder()
    X_encoded[column] = le.fit_transform(
        X_encoded[column].astype(str)
    )
    encoders[column] = le

# 5. Encode Target Variable

target_encoder = LabelEncoder()
y_encoded = target_encoder.fit_transform(y)

# 6. Train-Test Split

X_train, X_test, y_train, y_test = train_test_split(
    X_encoded,
    y_encoded,
    test_size=0.20,
    random_state=42
)

# 7. Create Model

model = DecisionTreeClassifier(random_state=42)

# 8. Train Model

model.fit(X_train, y_train)

print("MODEL TRAINED SUCCESSFULLY!")

# 9. Test Model

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy * 100, "%")

# 10. Save Model


# 10. Save Model and Encoders

os.makedirs("models", exist_ok=True)

# Save ML Model
with open("models/placement_model.pkl", "wb") as file:
    pickle.dump(model, file)

# Save Feature Encoders
with open("models/encoders.pkl", "wb") as file:
    pickle.dump(encoders, file)

# Save Target Encoder
with open("models/target_encoder.pkl", "wb") as file:
    pickle.dump(target_encoder, file)

print("MODEL SAVED SUCCESSFULLY!")
print("ENCODERS SAVED SUCCESSFULLY!")
print("TARGET ENCODER SAVED SUCCESSFULLY!")

