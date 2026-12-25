import os 
import openai
import pandas as pd  # <-- Fixed import here
import numpy as np
import chromadb
from scipy.spatial import distance
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction

#womens_clothing_e-commerce_reviews.csv
#Review Text

#Initialize your API Key
EMBEDDING_MODEL = "text-embedding-3-small"

#Loading the dataset
reviews = pd.read_csv("womens_clothing_e-commerce_reviews.csv") 
review_texts = reviews["Review Text"].dropna()

# Create and store the embeddings for reviews in one API call
client =  openai.OpenAI()
responses = client.embeddings.create(input =review_texts.tolist(),
model = EMBEDDING_MODEL).model_dump()  
embeddings = [response["embedding"] for response in responses["data"]]

#Define Topics
categories = ["Quality", "Fit", "Style", "Comfort"]

#Create embeddings for all cat
category_reponses = client.embeddings.create(input = categories, model = EMBEDDING_MODEL).model_dump()
category_embeddings = [embedding["embedding"] for embedding in category_reponses["data"]]
 
#Cosine Distace
def categorization_feedback(text_embedding, category_embeddings):
    similarities = [{"distance": distance.cosine(text_embedding, cab_embeddings), "index": i}
                    for i, cab_embeddings in enumerate(category_embeddings)]
    closest =  min(similarities, key= lambda x: x["distance"])  # <-- Fixed key to use "distance"
    return categories[closest["index"]]

feedback_categorization = [categorization_feedback(embedding, category_embeddings) for embedding in embeddings]


#Init Chroma Db
client = chromadb.PersistentClient()

#Define Vector
review_embeddings_db = client.create_collection(
    name = "review_embedding",
    embedding_funtion = OpenAIEmbeddingFunction(model ="text-embedding-3-small", api_key=os.environ["OPENAI_API_KEY"]))

#store embeddings
review_embeddings_db.add(
    documents = review_texts.tolist(),
    ids = [int(i) for i in range(len(review_texts))])


#Function of categorize feedbackreview_embedding
def find_similarites (input_text, vector_db, n = 3):
    collection = client.get_collection(
        name = "review_embedding",
        embedding_function = OpenAIEmbeddingFunction(model ="text-embedding-3-small", api_key=os.environ["OPENAI_API_KEY"])
        results = collection.query(
            query_texts = [input_text]
            n_results = n
        )
    )

example_review = "Absoultely wonderful - silky and sexy and comfortable"
most_similar_reviews = find_similarites(example_review, review_embeddings_db)
print(most_similar_reviews)


