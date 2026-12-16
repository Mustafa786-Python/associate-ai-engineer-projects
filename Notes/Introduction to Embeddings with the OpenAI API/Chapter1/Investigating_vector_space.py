#load opean  ai library and key 
from sklearn.manifold import TSNE
import numpy as np
Import matplotlib.pyplot as plt

articles = [
    {"headline": "Economic Growth Continues Amid Global Uncertainty", "topic": "Business"},
    {"headline": "Interest rates fall to historic lows", "topic": "Business"},
    {"headline": "Scientists Make Breakthrough Discovery in Renewable Energy", "topic": "Science"},
    {"headline": "India Successfully Lands Near Moon's South Pole", "topic": "Science"},
    {"headline": "New Particle Discovered at CERN", "topic": "Science"},
    {"headline": "Tech Company Launches Innovative Product to Improve Online Accessibility", "topic": "Tech"},
    {"headline": "Tech Giant Buys 49% Stake In AI Startup", "topic": "Tech"},
    {"headline": "New Social Media Platform Has Everyone Talking!", "topic": "Tech"},
    {"headline": "The Blues get promoted on the final day of the season!", "topic": "Sport"},
    {"headline": "1.5 Billion Tune-in to the World Cup Final", "topic": "Sport"},
]

headline_text = [article['headline'] for article in articles]

response = client.embeddings.create(
    model = "text-embedding-3-small",
    input = headline_text
)

response_dict = response.model_dump()

#Embeddings in list
for i, article in enumerate(articles):    
    article['embedding'] = response_dict['data'][i]['embedding']
    print(articles[:2])

#Implementing t-SNE
embeddings = [article['embedding'] for article in articles]
tsne = TSNE(n_components=2, perplexity=5)
embeddings_2d = tsne.fit_transform(np.array(embeddings))


#Visualizing the embeddings
plt.scatter(embeddings_2d[:, 0], embeddings_2d[:, 1])
topics = [article["topic"] for article in articles]
for i, topic in enumerate(topics):
    plt.annotate(topic, (embeddings_2d[i, 0], embeddings_2d[i, 1])
print.show()