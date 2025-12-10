# app/backend/llm/generator.py

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os



class Generator:
    def __init__(self, model="openai/gpt-4o-mini"):

        # Charger les variables .env
        load_dotenv() 
        os.environ["OPENAI_API_KEY"] = os.getenv("OPENROUTER_API_KEY")
        os.environ["OPENAI_API_BASE"] = "https://openrouter.ai/api/v1"
        os.environ["OPENAI_MODEL_NAME"] = "qwen/qwen-2.5-72b-instruct:free" #model

        # Instance le LLM LangChain
        self.llm = ChatOpenAI(model=model, temperature=0.2)

    def generate(self, prompt: str) -> str:
        try:
            response = self.llm.invoke([prompt])
            return response.content.strip()
        except Exception as e:
            return f"[ERREUR LLM] {str(e)}"
