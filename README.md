# Personalized AI Learning Recommendation System (Developing)


An AI‑driven adaptive learning platform that clusters learners, predicts performance, and recommends study resources using LLM‑based semantic search. This repo includes: ML training, REST API (FastAPI), Streamlit dashboard, FAISS vector search, and MySQL persistence.


## Features
- **Unsupervised clustering** (KMeans/GMM) for learner profiles
- **Supervised prediction** (RandomForest/NeuralNet) for score trends
- **LLM semantic search** over study materials with FAISS (optional Pinecone)
- **FastAPI** endpoints for integration with portals
- **Streamlit** dashboard for analytics & recommendations
- **MySQL** schema + minimal ORM connector


## Quickstart
```bash
# 1) Clone & env
python -m venv .venv && source .venv/bin/activate # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env


# 2) MySQL: create DB and apply schema
# Edit .env with MYSQL_URI (e.g., mysql+pymysql://user:pass@localhost:3306/learning)
python -m scripts.seed_demo_data # loads sample CSVs into MySQL


# 3) Train models
python -m src.training.train_clustering --from-db
python -m src.training.train_prediction --from-db


# 4) Build semantic index
python -m src.nlp.ingest --from-db # or --from-csv data/sample/materials.csv


# 5) Run API & Dashboard
uvicorn src.api.main:app --reload --port 8000
streamlit run src/dashboard/app.py
```