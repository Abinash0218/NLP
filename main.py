from nltk.tokenize import sent_tokenize,word_tokenize

# text=input("Enter your text: ")
# sentence=sent_tokenize(text)
# words=word_tokenize(text)
# print(sentence)
# print(words)

# rule-based
# if "money" in text:
#     print("Spam")
# else:
#     print("Not Spam") 

# Machine learning
# from sklearn.feature_extraction.text import CountVectorizer
# from sklearn.naive_bayes import MultinomialNB

# text=[
#     "free money now",
#     "hello friend",
#     "win the cash prize",
#     "how are you"
# ]
# lables=["spam","notspam","spam","notspam"]
# vectorizer=CountVectorizer()
# x=vectorizer.fit_transform(text)
# model=MultinomialNB()
# model.fit(x,lables)
# test=vectorizer.transform(["free prize"])
# print(model.predict(test))


# from nltk.corpus import stopwords
# from nltk.tokenize import word_tokenize

# text="I am an Indian"
# stop_words=set(stopwords.words('english'))
# print(stop_words)
# words=word_tokenize(text)
# print(words)
# filtered_text=[w for w in words if w.lower() not in stop_words]
# print(filtered_text)



from nltk.stem import PorterStemmer,WordNetLemmatizer

stemmer=PorterStemmer()
lemmatizer=WordNetLemmatizer()
words=["cars","peoples","families","studies"]
for word in words:
    print(stemmer.stem(word))
for word in words:
    print(lemmatizer.lemmatize(word))