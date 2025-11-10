# ✅ TASK 2: Chatbot for FAQs (Web Version)
# By Shibnath Sahoo

import streamlit as st
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -------------------------------------------------
# 🧩 1️⃣ PAGE CONFIG (Must be first Streamlit command)
# -------------------------------------------------
st.set_page_config(page_title="💬 FAQ Chatbot", page_icon="🤖", layout="centered")

# -------------------------------------------------
# 2️⃣ FAQ DATASET
# -------------------------------------------------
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

# -------------------------------------------------
# 3️⃣ NLP PREPROCESSING
# -------------------------------------------------
@st.cache_resource
def load_model():
    return spacy.load("en_core_web_sm")

nlp = load_model()

def preprocess(text):
    doc = nlp(text.lower())
    tokens = [token.lemma_ for token in doc if token.is_alpha and not token.is_stop]
    return " ".join(tokens)

faq_questions = [preprocess(f['question']) for f in faq_data]
faq_answers = [f['answer'] for f in faq_data]

# -------------------------------------------------
# 4️⃣ TF-IDF VECTORIZATION
# -------------------------------------------------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(faq_questions)

# -------------------------------------------------
# 5️⃣ RESPONSE FUNCTION
# -------------------------------------------------
def get_response(user_query):
    user_query_processed = preprocess(user_query)
    user_vec = vectorizer.transform([user_query_processed])
    similarity = cosine_similarity(user_vec, X)
    best_match_idx = similarity.argmax()
    best_score = similarity[0, best_match_idx]

    if best_score < 0.3:
        return "🤖 Sorry, I don’t have an answer for that."
    return faq_answers[best_match_idx]

# -------------------------------------------------
# 6️⃣ STREAMLIT WEB UI
# -------------------------------------------------
st.markdown("<h1 style='text-align:center;'>💬 FAQ Chatbot</h1>", unsafe_allow_html=True)
st.write("Ask me anything related to our services!")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input("You:", placeholder="Type your question here...")

if st.button("Send"):
    if user_input.strip() != "":
        response = get_response(user_input)
        st.session_state.chat_history.append(("🧑 You", user_input))
        st.session_state.chat_history.append(("🤖 Bot", response))
        st.rerun()

for sender, message in st.session_state.chat_history:
    st.markdown(f"**{sender}:** {message}")
