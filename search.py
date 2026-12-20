import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

with open("glossary.json", encoding="utf-8") as f:
    data = json.load(f)

terms = [d["term"] for d in data]
docs = [d["term"] + " " + d["term"] + " " + d["definition"] for d in data]

vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
matrix = vectorizer.fit_transform(docs)

def lookup(query, top=3):
    q = query.lower().strip()
    for d in data:
        if d["term"].lower() == q:
            return [d]
    scores = cosine_similarity(vectorizer.transform([query]), matrix)[0]
    best = scores.argsort()[::-1][:top]
    return [data[i] for i in best if scores[i] > 0.05]

if __name__ == "__main__":
    while True:
        question = input("Ask: ")
        if question.lower() in ("quit", "exit"):
            break
        results = lookup(question)
        if not results:
            print("Nothing found.\n")
        for r in results:
            print(r["term"] + ": " + r["definition"])
            print("   (" + r["source"] + ")\n")