from fastapi import FastAPI
from pydantic import BaseModel

from preprocessing.text_cleaner import clean_text
from embeddings.embedder import get_embedding
from retrieval.retriever import retrieve_docs
from prompts.prompt_builder import build_prompt
from llm.generator import generate_answer

app = FastAPI()

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask_question(payload: Question):
    # 1. Prétraitement
    query = clean_text(payload.question)

    # 2. Embedding
    query_vector = get_embedding(query)

    # 3. Recherche de documents
    docs = retrieve_docs(query_vector, top_k=3)

    # 4. Construction du prompt
    prompt = build_prompt(query, docs)

    # 5. Génération de la réponse
    answer = generate_answer(prompt)

    return {"question": query, "answer": answer, "docs": docs}
