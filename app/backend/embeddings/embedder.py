from langchain_huggingface import HuggingFaceEmbeddings

class Embedder:
    def __init__(self):
        self.embedder = HuggingFaceEmbeddings(model_name="./models/all-MiniLM-L6-v2")
        
        """ Commentaire : 

        Initialise un modèle d'embedding open source.
        Tu peux tester d'autres modèles : 
        - "all-mpnet-base-v2"
        - "multi-qa-mpnet-base-dot-v1"
        - "paraphrase-MiniLM-L3-v2"
        """

    def embed(self, text: str):
        return self.embedder.embed_query(text)
