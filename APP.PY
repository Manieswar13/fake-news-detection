APP.PY

import streamlit as st
import pandas as pd
import nltk
import string

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Download NLTK resources
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# ----------------------
# Load Dataset
# ----------------------
data = pd.read_csv("news.csv")

# ----------------------
# Preprocessing
# ----------------------
stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

def preprocess(text):
    text = text.lower()
    tokens = nltk.word_tokenize(text)
    tokens = [word for word in tokens if word.isalpha()]
    tokens = [word for word in tokens if word not in stop_words]
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    return " ".join(tokens)

data["clean_text"] = data["text"].apply(preprocess)

# ----------------------
# TF-IDF + Logistic Regression
# ----------------------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data["clean_text"])
y = data["label"]

model = LogisticRegression()
model.fit(X, y)

# ----------------------
# Streamlit UI
# ----------------------
st.title("📰 Fake News Detection App")

st.write("Detect whether a news article is REAL or FAKE using NLP.")

user_input = st.text_area("Enter News Text:")

if st.button("Predict"):
    cleaned = preprocess(user_input)
    vectorized = vectorizer.transform([cleaned])
    prediction = model.predict(vectorized)[0]
    probability = model.predict_proba(vectorized).max()

    st.subheader("Prediction:")
    st.success(prediction.upper())
    st.write("Confidence:", round(probability * 100, 2), "%")