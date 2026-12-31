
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
    def get_tracked_files(self):
        """Get all unique files and their metadata from the database"""
        result = self.collection.get()
        tracked_files = {}

        if result and result["metadatas"]:
            for metadata in result["metadatas"]:
                if metadata["source"] not in tracked_files:
                    tracked_files[metadata["source"]] = {
                        "hash": metadata["hash"],
                        "last_modified": metadata["last_modified"],
                        "source": metadata["source"],
                    }

        return tracked_files

    def remove_document_by_source(self, source):
        """Remove all entries for a specific source file"""
        result = self.collection.get(where={"source": source})
        if result and result["ids"]:
            self.collection.delete(ids=result["ids"])