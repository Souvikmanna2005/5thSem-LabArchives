from sklearn.feature_extraction.text import TfidfVectorizer
documents=["i love natural language processing.",
           "i love Machine Learning",
           "Natural language processing is interesting"]
vectorizer=TfidfVectorizer()
tfidf_matrix=vectorizer.fit_transform(documents)
words=vectorizer.get_feature_names_out()
print("words")
print("\nTfidf Matrix")
print(tfidf_matrix)
print(tfidf_matrix.toarray())