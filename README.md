# CodeAlpha_FAQChatbot
A chatbot that answers AI FAQs.

How it works: NLTK tokenizes and stems the text, TF-IDF turns it into vectors, and cosine similarity picks the closest FAQ. Scores below 0.35 get a fallback reply. Edit faqs.csv to change the topic.

## Run
    pip install -r requirements.txt
    streamlit run app.py
