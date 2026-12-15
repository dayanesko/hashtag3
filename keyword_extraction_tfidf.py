"""Baseline for comparison: TF-IDF over 1-3 word phrases (scikit-learn)."""
from preprocessing import clean_text
from sample_data import SAMPLES


def corpus():
    """The other texts that IDF is calculated against."""
    return [clean_text(row["text"]) for row in SAMPLES]


def extract_tfidf(text, top_n=5):
    from sklearn.feature_extraction.text import TfidfVectorizer
    text = clean_text(text)
    if not text:
        return []
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 3))
    try:
        vectorizer.fit([text] + corpus())
    except ValueError:  # only stop words
        return []
    weights = vectorizer.transform([text]).toarray()[0]
    terms = vectorizer.get_feature_names_out()
    order = sorted(range(len(terms)), key=lambda i: (-weights[i], -len(terms[i])))
    chosen, used = [], set()
    for i in order:
        words = set(terms[i].split())
        if weights[i] > 0 and not words & used:
            chosen.append(terms[i])
            used |= words
        if len(chosen) == top_n:
            break
    for i in order:  # not enough separate topics: allow overlapping phrases
        if len(chosen) >= top_n:
            break
        if weights[i] > 0 and terms[i] not in chosen:
            chosen.append(terms[i])
    return chosen
