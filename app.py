import json
import re
import nltk
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# NLTK preprocessing: tokenize, clean, and remove common stop words.
STOP_WORDS = {
    "a", "an", "the", "is", "are", "am", "was", "were", "do", "does",
    "did", "how", "what", "when", "where", "who", "why", "can", "could",
    "would", "should", "i", "we", "you", "my", "our", "your", "to",
    "for", "of", "in", "on", "at", "and", "or", "me", "it", "this",
    "that", " there", "be", "have", "has", "had"
}

def preprocess_text(text):
    text = text.lower()
    tokens = nltk.wordpunct_tokenize(text)
    cleaned_tokens = [
        token for token in tokens
        if re.search(r"[a-z0-9]", token) and token not in STOP_WORDS
    ]
    return " ".join(cleaned_tokens)

# Load the FAQ dataset.
with open("faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

questions = [item["question"] for item in faqs]
answers = [item["answer"] for item in faqs]

# Convert FAQ questions into TF-IDF vectors.
processed_questions = [preprocess_text(q) for q in questions]
vectorizer = TfidfVectorizer(ngram_range=(1, 2))
faq_vectors = vectorizer.fit_transform(processed_questions)

def get_answer(user_question):
    cleaned_question = preprocess_text(user_question)
    user_vector = vectorizer.transform([cleaned_question])

    scores = cosine_similarity(user_vector, faq_vectors)[0]
    best_index = scores.argmax()
    best_score = scores[best_index]

    # Avoid returning an unrelated answer when similarity is very low.
    if best_score < 0.15 or not cleaned_question.strip():
        return "Sorry, I could not find a suitable answer. Please try asking in a different way.", best_score

    return answers[best_index], best_score

# Streamlit user interface.
st.set_page_config(page_title="UniHelp Chatbot", page_icon="🎓")
st.title("🎓 UniHelp - University FAQ Chatbot")
st.write("Ask questions about admissions, fees, programs, exams, results, and campus facilities.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! Welcome to UniHelp. How can I help you today?"}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_question = st.chat_input("Type your university question here...")

if user_question:
    st.session_state.messages.append(
        {"role": "user", "content": user_question}
    )

    answer, score = get_answer(user_question)
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    st.rerun()

if st.button("Clear Chat"):
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! Welcome to UniHelp. How can I help you today?"}
    ]
    st.rerun()
