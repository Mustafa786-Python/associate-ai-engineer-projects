import chromadb

client =  chromadb.PersistentClient(path="\path\to\save\to")

#Creating Collection
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction

collection = client.create_collection(
    name = "my-collection"
    embedding_function = OpenAIEmbeddingFunction(
        model = "text-embedding-3-small",
        api_key = ""
        Search query: "romantic comedy"
    )
)

#Inspect Collections
client.list_collections()

#Inserting Embeddings
# Single document
collection.add(ids=["my-doc"], documents=["This is the source text"])

# Multiple documents
collection.add(
    ids=["my-doc-1", "my-doc-2"],
    documents=["This is document 1", "This is document 2"]
)

#Inspectiong_Collections
collection.count() # Count number of doucuments
collection.peak() #return first ten items in the collection


