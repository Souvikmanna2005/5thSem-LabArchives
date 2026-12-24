import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

#Download Tokenize data
nltk.download('punkt')
nltk.download('punkt_tab')

#Create a PorterStemmer
stemmer=PorterStemmer()

text='The boys are playing football and girls are dancing '

#Tokenize sentences
words=word_tokenize(text)

print('Original Words and Their Root Words: ')
print('------------------------------------')
for word in words:
    root=stemmer.stem(word)
    print(word,'--->',root)