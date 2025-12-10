from app.backend.database.chroma_db import ChromaDB

class Retriever:
    def __init__(self, persist_dir="./chroma_db"):
        self.db = ChromaDB(persist_dir=persist_dir)
        self.retriever = self.db.get_retriever(k=3)
        self.vectorstore = self.db.db 

    def retrieve(self, query: str):
        """ Récupère les passages pertinents """
        docs = self.retriever.get_relevant_documents(query)
        return docs
    

    def retrieve_by_vector(self, vector, k=3):
        docs = self.vectorstore.similarity_search_by_vector(vector, k=k)
        return docs
