import os
from dotenv import load_dotenv


load_dotenv()


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
USE_PINECONE = os.getenv("USE_PINECONE", "false").lower() == "true"
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY", "")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME", "learning-materials")
MYSQL_URI = os.getenv("MYSQL_URI", "mysql+pymysql://user:pass@localhost:3306/learning")
MODEL_DIR = os.getenv("MODEL_DIR", ".models")
FAISS_DIR = os.getenv("FAISS_DIR", ".faiss")


os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(FAISS_DIR, exist_ok=True)