
import chromadb
from chromadb.utils import embedding_functions
from hr.config import Config


class Database:
    def __init__(self):

        # Inizializzazione embeddings con Ollama
        self.embedding_function = embedding_functions.OllamaEmbeddingFunction(
            url=Config.EMBEDDING_URL,
            model_name=Config.MODEL_NAME
        )

        # Inizializzazione database persistente
        self.client = chromadb.PersistentClient(
            path=Config.PERSISTENT_DIR
        )

        self.collection = self.client.get_or_create_collection(
            name=Config.COLLECTION_NAME,
            embedding_function=self.embedding_function
        )

    def add_documents(self, documents, metadatas, ids):
        self.collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )

    def query(self, query_text, n_results=1):
        return self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
