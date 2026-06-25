from preprocess import load_and_clean_data
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib

# Load cleaned data
df = load_and_clean_data("../data/flights.csv")

# Target
y = df['ArrDelay']

# Features
X = df.drop(columns=['ArrDelay'])

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Accuracy
score = model.score(X_test, y_test)
print("Model Accuracy:", score)

# Save model + column names
joblib.dump((model, X.columns), "../models/model.pkl")

print("✅ Model trained and saved successfully!")