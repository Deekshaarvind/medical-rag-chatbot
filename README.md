# 🩺 AI Medical RAG Chatbot

A simple AI-powered medical assistant that uses Retrieval-Augmented Generation (RAG) to answer queries about diseases, symptoms, and treatments.

---

## 🚀 Features

- 🔍 Disease prediction based on symptoms
- 💬 Chatbot-style interaction
- ⚡ Fast keyword + semantic search
- 📊 Supports multiple medical datasets
- 🧠 Uses Sentence Transformers + FAISS

---

## 🛠 Tech Stack

- Python
- Streamlit
- Sentence Transformers
- FAISS
- SQLite

---

## 📂 Project Structure
medical-rag-project/
│

├── app/

│ ├── ui.py # Streamlit UI

│ ├── create_db.py # Database creation script

│ ├── merge_data.py

│ └── main.py

│

├── data/ # Datasets

├── .gitignore

└── README.md


---

## ⚙️ Setup Instructions

### 1. Install dependencies
pip install -r requirements.txt


### 2. Create database
python app/create_db.py


### 3. Run application
streamlit run app/ui.py


---

## 💡 Example Queries

- symptoms of fever
- treatment for diabetes
- cough fatigue disease

---

## ⚠️ Disclaimer

This system is for educational purposes only and should not be used for real medical diagnosis.

---

## 👨‍💻 Author

Developed as part of internship project.
