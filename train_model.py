import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

# Load dataset
data = pd.read_csv("emails.csv")

# Convert text into numerical features
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data["text"])

# Labels
y = data["label"]

# Train model
model = LogisticRegression()
model.fit(X, y)

# Save model and vectorizer
with open("model.pkl", "wb") as f:
    pickle.dump((model, vectorizer), f)

print("✅ Model trained and saved as model.pkl")
