"""
Training Script — TA-11 Artificial Neural Network (ANN)
Studi Kasus Anti-Mainstream: IoT Smoke & Fire Alarm Detection (PyroGuard AI)
Dataset Kaggle: https://www.kaggle.com/datasets/deepcontractor/smoke-detection-dataset
Author: Sigit Miraj Permana (301240037) — Teknik Informatika UNIBBA
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix, classification_report
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from tensorflow.keras.optimizers import Adam
from tensorflow.keras import callbacks

# 1. Load Data
df = pd.read_csv("data/smoke_detection_iot_sample.csv")
X = df.drop("Fire_Alarm", axis=1)
y = df["Fire_Alarm"]

# 2. Preprocessing: Imputation & StandardScaler
X = X.fillna(X.median())
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Build ANN Architecture
model = Sequential([
    Dense(32, activation="relu", input_dim=X_train.shape[1]),
    Dense(16, activation="relu"),
    Dropout(0.25),
    Dense(8, activation="relu"),
    Dropout(0.3),
    Dense(1, activation="sigmoid")
])

# 4. Compile & Train
early_stop = callbacks.EarlyStopping(
    min_delta=0.001, patience=15, restore_best_weights=True
)
model.compile(optimizer=Adam(learning_rate=0.001), loss="binary_crossentropy", metrics=["accuracy"])
history = model.fit(
    X_train, y_train, batch_size=32, epochs=100,
    validation_split=0.2, callbacks=[early_stop]
)

# 5. Evaluate
y_pred = (model.predict(X_test) > 0.5).astype(int)
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
