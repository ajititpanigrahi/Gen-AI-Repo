import numpy as np

sentence = "I Love AI"

#Tokenization
tokens = sentence.split()
print(tokens) #['I', 'Love', 'AI']

#Token ID's
vocab = {
    "I" : 1,
    "Love" : 2,
    "AI" : 3
}

token_ids = [vocab[word] for word in tokens]
print(token_ids)

embedding_table = {
    1 : [0.1,0.5],
    2 : [0.7,0.2],
    3 : [0.9,0.6]
}

embeddings = np.asarray([embedding_table[id] for id in token_ids])
print(embeddings)