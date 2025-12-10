from app.backend.embeddings.embedder import Embedder
from app.backend.retrieval.retriever import Retriever
from app.backend.prompts.prompt_builder import PromptBuilder
from app.backend.llm.generator import Generator



class RAGPipeline:
    def __init__(self):
        # Load retriever, embedder, generator, etc.
        self.embedder = Embedder()
        #self.retriever = Retriever().retriever
        self.retriever = Retriever()

        self.prompt_builder = PromptBuilder()
        self.generator = Generator()

        pass

    def query(self, text):
                # 1. Embedding de query user
        vector_user = self.embedder.embed(text)
        print(f"[DEBUG] Taille embedding: {len(vector_user)}")

        # Retrieve top-k docs-----------------------------------
        #docs = self.retriever.get_relevant_documents(text)
        #nouveau pour voir le flux de comparaison
        # 3. Affichage des documents récupérés (exemple)
        docs = self.retriever.retrieve_by_vector(vector_user, k=3)

        print(f"[DEBUG] {len(docs)} docs récupérés")

        # 4. Construire le prompt
        prompt = self.prompt_builder.build(text, docs)
        print(f"[DEBUG] Prompt construit:\n{prompt[:500]}...")

        #5. Générer réponse via LLM
        answer = self.generator.generate(prompt)

        # 5. Ajouter sources
        sources = "\n".join([f"- {d.metadata.get('source', 'inconnu')}" for d in docs])
        return f"{answer}\n\nSources:\n{sources}"
    

        # response = "Réponse simulée.\n\nSources:\n"
        # for d in docs:
        #     response += f"- {d.page_content[:200]}...\n"

        # return response
    
