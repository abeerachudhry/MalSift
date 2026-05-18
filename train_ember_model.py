import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

print("Loading EMBER dataset...")

# LOAD DATASET
df = pd.read_parquet(
    "ember_data/train_ember_2018_v2_features.parquet"
)

print("Loaded:", df.shape)

# LABEL COLUMN
label_column = "Label"

# =========================
# FIX 1: CLEAN FEATURE SET
# =========================
X = df.drop(columns=[label_column])
y = df[label_column]

# =========================
# FIX 2: SAMPLE BEFORE SPLIT
# =========================
data = X.copy()
data[label_column] = y

data_sample = data.sample(n=50000, random_state=42)

X = data_sample.drop(columns=[label_column])
y = data_sample[label_column]

print("Training RandomForest...")

# =========================
# TRAIN TEST SPLIT
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# =========================
# MODEL
# =========================
model = RandomForestClassifier(
    n_estimators=150,
    n_jobs=-1,
    random_state=42
)

# TRAIN
model.fit(X_train, y_train)

# PREDICT
pred = model.predict(X_test)

# ACCURACY
acc = accuracy_score(y_test, pred)

print("Accuracy:", acc)

# =========================
# SAVE MODEL
# =========================
joblib.dump(model, "models/ember_model.pkl")

print("Model saved successfully")
