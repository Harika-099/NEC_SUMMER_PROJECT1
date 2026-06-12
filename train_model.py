import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# ---------------- LOAD DATA ---------------- #

df = pd.read_csv(
    "data/customer_churn_dataset-training-master.csv"
)

# ---------------- CLEAN DATA ---------------- #

df.dropna(inplace=True)

# ---------------- ENCODING ---------------- #

label_cols = [
    "Gender",
    "Subscription Type",
    "Contract Length"
]

encoders = {}

for col in label_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

# ---------------- FEATURES & TARGET ---------------- #

X = df.drop(
    ["CustomerID", "Churn"],
    axis=1
)

y = df["Churn"]

# Feature order verify cheyyadaniki
print("\nFeature Order:")
print(X.columns.tolist())

# ---------------- TRAIN TEST SPLIT ---------------- #

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ---------------- MODEL ---------------- #

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# ---------------- ACCURACY ---------------- #

accuracy = model.score(
    X_test,
    y_test
)

print("\nAccuracy:", accuracy)

# ---------------- SAVE MODEL ---------------- #

joblib.dump(
    model,
    "churn_model.pkl"
)

# ---------------- SAVE ENCODERS ---------------- #

joblib.dump(
    encoders,
    "encoders.pkl"
)

print("\nModel Saved Successfully")
print("Encoders Saved Successfully")