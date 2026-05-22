from nltk.tokenize import sent_tokenize,word_tokenize

text=input("Enter your text: ")
sentence=sent_tokenize(text)
words=word_tokenize(text)
print(sentence)
print(words)