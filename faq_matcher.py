
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

with open("faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

questions = [faq["question"] for faq in faqs]

vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(questions)


def find_best_faq(user_question):

    user_vector = vectorizer.transform([user_question])

    similarities = cosine_similarity(user_vector, faq_vectors)

    best_index = similarities.argmax()
    best_score = similarities[0][best_index]

    print("FAQ Similarity Score:", best_score)

    if best_score < 0.35:
        return None

    return faqs[best_index]["answer"]
