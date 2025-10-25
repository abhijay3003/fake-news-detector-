import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score
import pickle
from preprocess import clean_text, vectorize_text
import os

# Load and clean data
df = pd.read_csv('data/train.csv')
df['news'] = df['news'].fillna('').apply(clean_text)

# Vectorize
X, vectorizer = vectorize_text(df['news'])
y = df['label']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = PassiveAggressiveClassifier()
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# Save model and vectorizer
os.makedirs('models', exist_ok=True)
pickle.dump(model, open('models/fake_news_model.pkl', 'wb'))
pickle.dump(vectorizer, open('models/vectorizer.pkl', 'wb'))