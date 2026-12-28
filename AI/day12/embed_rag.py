import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import numpy as np   #Perform mathematical calculations
from sentence_transformers import SentenceTransformer    #Convert text into embeddings


def cosine_similarity(a, b):
    return np.dot(a, b) / (       #Calculates the dot product.
        np.linalg.norm(a) * np.linalg.norm(b)   #Calculates the multilpe of magnitude (length) of vector
    )


model = SentenceTransformer("all-MiniLM-L6-v2") #384
text = "Machine learning is fun."

# embedding=model.encode(text)
# print(embedding.shape)
# print(embedding[:10])

t1="There are 24 Lions"
t2="cat is a wild animal"

v1=model.encode(t1)
v2=model.encode(t2)
print(cosine_similarity(v1, v2))