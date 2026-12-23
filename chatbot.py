import csv
from pathlib import Path

from nltk.stem import PorterStemmer
from nltk.tokenize import wordpunct_tokenize
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

stemmer = PorterStemmer()
FALLBACK = "Sorry, I don't know that one. Try asking about AI or machine learning."


def preprocess(text):
    """Lowercase, tokenize, drop punctuation and stop words, then stem."""
    tokens = wordpunct_tokenize(text.lower())
    return [stemmer.stem(t) for t in tokens if t.isalnum() and t not in ENGLISH_STOP_WORDS]


class FAQBot:
    def __init__(self, path=Path(__file__).with_name("faqs.csv"), threshold=0.35):
        with open(path, newline="", encoding="utf-8") as f:
            self.faqs = list(csv.DictReader(f))
        self.threshold = threshold
        self.vectorizer = TfidfVectorizer(analyzer=preprocess)
        self.matrix = self.vectorizer.fit_transform([x["question"] for x in self.faqs])

    def reply(self, question):
        scores = cosine_similarity(self.vectorizer.transform([question]), self.matrix)[0]
        best = scores.argmax()
        if scores[best] < self.threshold:
            return FALLBACK, float(scores[best])
        return self.faqs[best]["answer"], float(scores[best])
