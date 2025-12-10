# init_db.py
from app.backend.database.chroma_db import ChromaDB

if __name__ == "__main__":
    db = ChromaDB(persist_dir="./chroma_db")
    db.build_from_files(["app/faq.txt"])   
    print("✅ faq.txt indexé dans ChromaDB !")
