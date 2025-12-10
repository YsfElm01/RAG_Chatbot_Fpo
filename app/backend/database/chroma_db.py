from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from app.backend.embeddings.embedder import Embedder
import os
from typing import List 

class ChromaDB:
    def __init__(self, persist_dir="./chroma_db"):
        self.persist_dir = persist_dir
        self.embedder = Embedder().embedder  # HuggingFace embeddings
        self.db = None

    def build_from_files(self, file_paths: List[str]):
        """ Charger documents, chunker et indexer """
        docs = []
        for file_path in file_paths:
            loader = TextLoader(file_path, encoding="utf-8")
            docs.extend(loader.load())

        #Chunking
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,    # 500 tokens environ
            chunk_overlap=50   # petit overlap pour ne pas perdre le contexte
        )
        chunked_docs = splitter.split_documents(docs)

        #Créer / Sauvegarder Chroma
        self.db = Chroma.from_documents(
            documents=chunked_docs,
            embedding=self.embedder,
            persist_directory=self.persist_dir
        )
        #self.db.persist()

    def load(self):
        """ Charger une DB déjà créée """
        self.db = Chroma(
            embedding_function=self.embedder,
            persist_directory=self.persist_dir
        )

    def get_retriever(self, k=3):
        if not self.db:
            self.load()
        return self.db.as_retriever(search_kwargs={"k": k})
