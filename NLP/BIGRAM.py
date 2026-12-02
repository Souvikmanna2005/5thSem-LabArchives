#DEMONSTRATE THE BI_GRAM MODEL TO ANALYSE THE PROBABILITY DISTRIBUTION ACROSS SENTENCES

from collections import Counter
#Training sentences
sentences=[
    "I like NLP",
    "I like Python",
    "I study NLP",
    "I study Python"
]

#Initialize counters
unigram_counts=Counter()
bigram_counts=Counter()

#count unigrams and bigrams
for sentence in sentences:
    words=sentence.lower().split()
    unigram_counts.update(words)
    for i in range(len(words)-1):
        bigram=(words[i],words[i+1])
        bigram_counts[bigram]+=1

#Calculate sentence probabilities
print("Bigram Sentence Probabilities::\n")

for sentence in sentences:
    words=sentence.lower().split()
    probability=unigram_counts[words[0]]/sum(unigram_counts.values())
    for i in range(len(words)-1):
        bigram=(words[i],words[i+1])
        bigram_probability=(bigram_counts[bigram]/unigram_counts[words[i]])

        probability*=bigram_probability
    print(sentence,":",round(probability,6))