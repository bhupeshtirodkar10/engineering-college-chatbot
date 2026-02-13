import pandas as pd
import nltk
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download tokenizer (only first time)
nltk.download('punkt')

# Load FAQ dataset
df = pd.read_csv("data/faq.csv")

questions = df["question"].astype(str).tolist()
answers = df["answer"].astype(str).tolist()

# Text preprocessing
def preprocess(text):
    text = text.lower()
    text = "".join(ch for ch in text if ch not in string.punctuation)
    return text

processed_questions = [preprocess(q) for q in questions]

# Convert text to TF-IDF vectors
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(processed_questions)


def get_response(user_input):
    user_input = preprocess(user_input)
    user_vec = vectorizer.transform([user_input])

    similarity = cosine_similarity(user_vec, tfidf_matrix)
    best_match = similarity.argmax()
    score = similarity[0][best_match]

    # If similarity too low → unknown question
    if score < 0.3:
        return "Sorry, I don't understand. Please ask a college-related question."

    return answers[best_match]
