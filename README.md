# 🔍 Similar Things App for Kids

An AI-powered educational app that helps children discover **semantic similarities** between everyday objects, animals, and concepts — built with **LangChain**, **OpenAI**, **ChromaDB**, and **Streamlit**.

---

## 🌟 Features

| Feature | Description |
|---|---|
| 🔍 Find Similar | Enter any item and find the most semantically similar things |
| ⚖️ Compare Two | Pick two items and get a fun, kid-friendly comparison |
| 🗂️ Browse | Explore all items by category |
| 🎲 Random | Discover random items for surprise learning |

---

## 🚀 Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/similar-things-app.git
cd similar-things-app
```

### 2. Create virtual environment
```bash
python -m venv langchain-env
# Windows:
langchain-env\Scripts\activate
# macOS/Linux:
source langchain-env/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your API key
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 5. Generate the dataset
```bash
python data_generator.py
```

### 6. Run the Streamlit app
```bash
streamlit run streamlit_app.py
```

---

## 📁 Project Structure

```
similar-things-app/
├── streamlit_app.py      # 🖥️  Streamlit UI
├── main.py               # 🧠  Core app logic (SimilarThingsApp class)
├── data_generator.py     # 🏭  Dataset generator
├── requirements.txt      # 📦  Dependencies
├── .env.example          # 🔑  API key template
├── .gitignore
└── README.md
```

---

## 🛠️ Tech Stack

- **[LangChain](https://langchain.com/)** — LLM orchestration
- **[OpenAI GPT-3.5-turbo](https://openai.com/)** — Text generation & embeddings
- **[ChromaDB](https://www.trychroma.com/)** — Vector database for similarity search
- **[Streamlit](https://streamlit.io/)** — Web UI

---

## ☁️ Deploy on Streamlit Cloud

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Set `streamlit_app.py` as the main file
5. Add `OPENAI_API_KEY` in **Secrets** settings
6. Click Deploy! 🚀

---

## 📖 How It Works

1. **Data Generation** — GPT-3.5 generates kid-friendly items and descriptions across 8 categories
2. **Embeddings** — OpenAI Embeddings convert descriptions into vector representations
3. **Vector Search** — ChromaDB finds semantically similar items using cosine similarity
4. **LLM Explanation** — GPT-3.5 explains similarities in simple, engaging language for kids

---

## 👨‍💻 Part of LangChain MasterClass — Project 3
