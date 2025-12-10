
from app import create_app
from dotenv import load_dotenv
import os
from app.rag_model import RAGPipeline 


load_dotenv()

app = create_app()

#Instancie et attache le moteur RAG
app.rag_engine = RAGPipeline()

#Enregistre les routes
# app.register_blueprint(bp)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
    print("[INFO] rag_engine attached:", hasattr(app, "rag_engine"))


