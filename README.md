# 📰 Fake News Detector

A Python-based machine learning project that detects whether a news statement is real or fake using Natural Language Processing (NLP) and a PassiveAggressiveClassifier. It includes a training pipeline, a Flask API, and a Streamlit web interface.

---

## 📌 Features

- ✅ Clean and preprocess raw news text
- ✅ Train a TF-IDF + PassiveAggressiveClassifier model
- ✅ Save and reuse trained model and vectorizer
- ✅ Streamlit UI for interactive prediction
- ✅ Flask API for programmatic access
- ✅ One-click launcher script (`run.bat`)

---

## 🗂️ Folder Structure

```
fake-news-detector/
├── app/
│   ├── streamlit_ui.py       # Streamlit frontend
│   ├── predict.py            # Loads model and predicts
│   ├── preprocess.py         # Text cleaning and vectorization
│   └── train_model.py        # Model training script
├── data/
│   └── train.csv             # Raw dataset (news + label)
├── models/
│   ├── fake_news_model.pkl   # Trained classifier
│   └── vectorizer.pkl        # TF-IDF vectorizer
├── requirements.txt          # Python dependencies
├── run.bat                   # One-click launcher (Windows)
├── README.md                 # Project documentation
```

---

## 📥 Dataset

- Download `train.csv` from:
  - GitHub Dataset or Kaggle Dataset

- Required columns:
  - `news`: the news statement (text)
  - `label`: 0 = Real, 1 = Fake

Place it in the `data/` folder:
```
fake-news-detector/data/train.csv
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/fake-news-detector.git
cd fake-news-detector
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
# OR
source venv/bin/activate  # macOS/Linux
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 How to Run

### ▶️ Option 1: One-Click
```bash
run.bat
```

### ▶️ Option 2: Manual

#### Train Model
```bash
python app/train_model.py
```

#### Run Streamlit
```bash
streamlit run app/streamlit_ui.py
```

---

## 🧪 Sample Inputs

| Statement | Expected Output |
|----------|----------------|
| "The United Nations has announced a new global initiative to reduce carbon emissions by 40% before 2035." | ✅ Real |
| "Drinking bleach cures COVID-19 instantly, says new study." | 🚨 Fake |
| "India's GDP grew by 7.8% in the last quarter, according to the Ministry of Finance." | ✅ Real |
| "The Prime Minister resigned secretly last night and was replaced by an AI robot." | 🚨 Fake |

---

## 📦 API Usage

Run Flask API:
```bash
python app/api.py
```

### Endpoint
```
POST /predict
```

### Request

```json
{ "text": "Your news statement here" }
```

### Response

```json
{ "prediction": "Fake" }
```

---

## 🌐 Deployment

- Deploy to Streamlit Cloud
- Docker support
- Host API on Render / Railway / Hugging Face Spaces

---

## 🛠️ Tech Stack

- Python 3.x
- Streamlit
- Flask
- Scikit-learn
- NLTK
- Pandas

---

## 📄 License

Licensed under the MIT License.

---

## 🙌 Acknowledgments

- Kaggle: Fake News Dataset
- Streamlit
- scikit-learn
