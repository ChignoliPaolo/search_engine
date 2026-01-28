# 🔍 Semantic search engine on ticketing knowledge base

GitHub project implementing an **intelligent search engine** over a ticketing document base: **Streamlit** interface with search bar, connection to a **textual ticket database**, and **semantic similarity** search.

## Features

- **Streamlit interface**: search bar and results ranked by relevance
- **Ticketing database**: SQLite with tickets (title, description, category, status, priority)
- **Semantic search**: multilingual embeddings (sentence-transformers) and cosine similarity
- **Persistent index**: embeddings are saved and reloaded for fast startup

## Requirements

- Python 3.10+
- Dependencies listed in `requirements.txt`

## Installation and run

```bash
# Clone the repository (or use the project folder)
git clone https://github.com/YOUR_USERNAME/search_engine.git
cd search_engine

# Create and activate a virtual environment (recommended)
python -m venv .venv
.venv\Scripts\activate   # Windows
# source .venv/bin/activate   # Linux/macOS

# Install dependencies
pip install -r requirements.txt

# Populate the database with sample tickets (first time only).
# If you had a previous DB with Italian schema, remove data/tickets.db and data/embeddings.npy first.
python seed_data.py

# Start the Streamlit app
streamlit run app.py
```

Open your browser at the URL shown (usually `http://localhost:8501`).

## Usage

1. In the search bar, type a question or a description of the issue (e.g. *"can't log in"*, *"wrong invoice"*, *"slow system"*).
2. Results are ranked by **semantic similarity**: you get relevant tickets even without using the exact same words.
3. In the sidebar you can see the number of indexed tickets and use **Rebuild index** after changing the database.

## Project structure

```
search_engine/
├── app.py           # Streamlit interface
├── config.py        # Configuration (paths, model, top-k)
├── database.py      # DB connection and ticket read/write
├── search_engine.py # Embeddings and similarity search
├── seed_data.py     # Script to populate DB with sample data
├── requirements.txt
├── README.md
└── data/            # Database and embeddings cache (created at runtime)
    ├── tickets.db   # SQLite (excluded from git via .gitignore)
    └── embeddings.npy
```

## Customization

- **Embedding model**: in `config.py` you can change `EMBEDDING_MODEL` (e.g. other models from [sentence-transformers](https://www.sbert.net/docs/pretrained_models.html)).
- **Number of results**: edit `TOP_K_RESULTS` in `config.py`.
- **Real data**: replace the data in `seed_data.py` or insert tickets via `database.insert_ticket()`; then use “Rebuild index” in the app.

## License

MIT (or whichever license you prefer for your GitHub repo).
