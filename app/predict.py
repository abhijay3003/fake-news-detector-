import pickle
from preprocess import clean_text

model = pickle.load(open(r"C:\codes\fake-news-detector\models\fake_news_model.pkl", "rb"))
vectorizer = pickle.load(open(r"C:\codes\fake-news-detector\models\vectorizer.pkl", "rb"))

def predict_news(text):
    cleaned = clean_text(text)
    vectorized = vectorizer.transform([cleaned])
    return model.predict(vectorized)[0]
