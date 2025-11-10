# ✅ TASK 2: Chatbot for FAQs
# Complete End-to-End Code

import json
import spacy
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -------------------------------
# 1️⃣  FAQ DATASET (you can edit or expand this list)
# -------------------------------
faq_data = [
    {"question": "What are your business hours?", 
     "answer": "We are open from 9 AM to 6 PM, Monday to Friday."},

    {"question": "Where is your office located?", 
     "answer": "Our main office is in downtown San Francisco."},

    {"question": "How can I reset my password?", 
     "answer": "You can reset your password from the account settings page."},

    {"question": "Do you offer customer support?", 
     "answer": "Yes, our support team is available via chat and email 24/7."},

    {"question": "How can I contact support?", 
     "answer": "You can contact support via email at support@example.com."},

    {"question": "Do you provide refunds?", 
     "answer": "Yes, we offer refunds within 30 days of purchase with valid proof."}
]

# -------------------------------
# 2️⃣  NLP PREPROCESSING
# -------------------------------
print("Loading language model (this might take a moment)...")
nlp = spacy.load("en_core_web_sm")

def preprocess(text):
    """Clean and lemmatize text using SpaCy."""
    doc = nlp(text.lower())
    tokens = [token.lemma_ for token in doc 
              if token.is_alpha and not token.is_stop]
    return " ".join(tokens)

faq_questions = [preprocess(f['question']) for f in faq_data]
faq_answers = [f['answer'] for f in faq_data]

# -------------------------------
# 3️⃣  VECTORIZE QUESTIONS (TF-IDF)
# -------------------------------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(faq_questions)

# -------------------------------
# 4️⃣  RESPONSE FUNCTION
# -------------------------------
def get_response(user_query):
    """Return the most similar FAQ answer for the user's question."""
    user_query_processed = preprocess(user_query)
    user_vec = vectorizer.transform([user_query_processed])
    similarity = cosine_similarity(user_vec, X)
    best_match_idx = similarity.argmax()
    best_score = similarity[0, best_match_idx]
    
    # If similarity is low, bot doesn't understand
    if best_score < 0.3:
        return "🤖 I'm sorry, I don't have an answer for that."
    
    return faq_answers[best_match_idx]

# -------------------------------
# 5️⃣  SIMPLE CHAT LOOP
# -------------------------------
print("🤖 FAQ Chatbot is ready! Type 'quit' to exit.")
while True:
    user_input = input("\nYou: ")
    if user_input.lower() == "quit":
        print("Bot: Goodbye! 👋")
        break
    response = get_response(user_input)
    print("Bot:", response)
# ✅ TASK 2: Chatbot for FAQs
# Complete End-to-End Code

import json
import spacy
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -------------------------------
# 1️⃣  FAQ DATASET (you can edit or expand this list)
# -------------------------------
faq_data = [
    {"question": "What are your business hours?", 
     "answer": "We are open from 9 AM to 6 PM, Monday to Friday."},

    {"question": "Where is your office located?", 
     "answer": "Our main office is in downtown San Francisco."},

    {"question": "How can I reset my password?", 
     "answer": "You can reset your password from the account settings page."},

    {"question": "Do you offer customer support?", 
     "answer": "Yes, our support team is available via chat and email 24/7."},

    {"question": "How can I contact support?", 
     "answer": "You can contact support via email at support@example.com."},

    {"question": "Do you provide refunds?", 
     "answer": "Yes, we offer refunds within 30 days of purchase with valid proof."}
]

# -------------------------------
# 2️⃣  NLP PREPROCESSING
# -------------------------------
print("Loading language model (this might take a moment)...")
nlp = spacy.load("en_core_web_sm")

def preprocess(text):
    """Clean and lemmatize text using SpaCy."""
    doc = nlp(text.lower())
    tokens = [token.lemma_ for token in doc 
              if token.is_alpha and not token.is_stop]
    return " ".join(tokens)

faq_questions = [preprocess(f['question']) for f in faq_data]
faq_answers = [f['answer'] for f in faq_data]

# -------------------------------
# 3️⃣  VECTORIZE QUESTIONS (TF-IDF)
# -------------------------------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(faq_questions)

# -------------------------------
# 4️⃣  RESPONSE FUNCTION
# -------------------------------
def get_response(user_query):
    """Return the most similar FAQ answer for the user's question."""
    user_query_processed = preprocess(user_query)
    user_vec = vectorizer.transform([user_query_processed])
    similarity = cosine_similarity(user_vec, X)
    best_match_idx = similarity.argmax()
    best_score = similarity[0, best_match_idx]
    
    # If similarity is low, bot doesn't understand
    if best_score < 0.3:
        return "🤖 I'm sorry, I don't have an answer for that."
    
    return faq_answers[best_match_idx]

# -------------------------------
# 5️⃣  SIMPLE CHAT LOOP
# -------------------------------
print("🤖 FAQ Chatbot is ready! Type 'quit' to exit.")
while True:
    user_input = input("\nYou: ")
    if user_input.lower() == "quit":
        print("Bot: Goodbye! 👋")
        break
    response = get_response(user_input)
    print("Bot:", response)

