articles = [
    {"headline": "Economic Growth Continues Amid Global Uncertainty",
     "topic": "Business",
     "keywords": ["economy", "business", "finance"]},
    {"headline": "Tech Giants Invest Billions in Artificial Intelligence",
     "topic": "Technology",
     "keywords": ["ai", "technology", "investment"]},
    {"headline": "Global Markets Rally as Inflation Rates Stabilize",
     "topic": "Business",
     "keywords": ["stocks", "markets", "inflation"]},
    {"headline": "Breakthrough Vaccine Shows Promise in Clinical Trials",
     "topic": "Health",
     "keywords": ["vaccine", "health", "medicine"]},
    {"headline": "1.5 Billion Tune-in to the World Cup Final",
     "topic": "Sport",
     "keywords": ["soccer", "world cup", "tv"]}
]

def create_article_text(article):
    return f"""
Headline: {article["headline"]}
Topic: {article["topic"]}
Keywords: {", ".join(article["keywords"])}
"""

print(create_article_text(articles[-1]))


#Creating enriched embeddings:
article_texts = [create_article_text(article) for article in articles]

article_embeddings = create_embeddings(article_texts)
print(article_embeddings)

#Computing distances
from scipy.spatial import distance

def find_n_closest(query_vector, embeddings, n=3):
  distances = []
  for index, embedding in enumerate(embeddings):
    dist = distance.cosine(query_vector, embedding)
    distances.append({"distance": dist, "index": index})
  distances_sorted = sorted(distances, key=lambda x: x["distance"])
  return distances_sorted[0:n]


#Retuning the search results
query_text = "AI"
query_vector = create_embeddings(query_text)[0]

hits = find_n_closest(query_vector, article_embeddings)

for hit in hits:
    article = articles[hit['index']]
    print(article['headline'])