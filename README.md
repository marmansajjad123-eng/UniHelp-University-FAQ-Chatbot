# UniHelp – University FAQ Chatbot

## Live Demo

Try UniHelp – University FAQ Chatbot:

🚀 **[Launch UniHelp Chatbot](https://uniapp-university-faq-chatbot-ywdokediqp4zf4aarntt7r.streamlit.app/)**

## Project Overview
UniHelp is an AI-based FAQ Chatbot developed using Python and Natural Language Processing (NLP). It helps students find answers to common university-related questions.

The chatbot uses TF-IDF and Cosine Similarity to identify the most relevant FAQ and display its answer.

## Features
- 100 predefined FAQs.
- University-related question answering.
- NLP text preprocessing using NLTK.
- TF-IDF text vectorization.
- Cosine Similarity for question matching.
- Interactive chatbot interface using Streamlit.
- Clear Chat functionality.

## Technologies Used
- Python
- NLTK
- Scikit-learn
- Streamlit

## Project Structure

```text
UniHelp/
│
├── app.py
├── faqs.json
├── requirements.txt
└── README.md
```

## Installation

1. Download or clone the project.
2. Open the project folder in VS Code.
3. Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Application

Execute the following command:

```bash
streamlit run app.py
```

The chatbot will open in your web browser.

## How It Works

1. The user enters a question.
2. NLTK preprocesses the text.
3. TF-IDF converts questions into numerical vectors.
4. Cosine Similarity compares the user's question with stored FAQs.
5. The chatbot displays the best matching answer.

## Dataset
The project contains 100 university-related FAQs covering:

- Admissions
- Fees and Scholarships
- Academic Programs
- Registration
- Classes
- Examinations
- Results
- Library
- Campus Facilities
- Student Support

## Internship
Developed as part of the CodeAlpha Artificial Intelligence Internship.

## Project Name
UniHelp – University FAQ Chatbot

## 👨‍💻 Developed By

**Muhammad Arman Sajjad**

BSCS Student | Python & AI Enthusiast

GitHub: [@marmansajjad123-eng](https://github.com/marmansajjad123-eng)

---